#!/bin/python3

from ast import arg
import json
import argparse
import subprocess
import numpy as np
import sys

from parse_PRG import parse_PRG, show_ProcInfo, get_ProcName, parse_hostname
from parse_PRD import parse_PRD, draw_PRD
from parse_PRC import parse_PRC, draw_PRC
from parse_PRM import parse_PRM, draw_PRM
from parse_PRN import parse_PRN, draw_PRN
from parse_SYS import parse_SYS, draw_sys, parse_percpu, draw_percpu, parse_taskusage_percpu, draw_taskusage_percpu
from parse_DSK import parse_DSK, draw_dsk
from parse_PSI import parse_PSI, draw_psi
from parse_SOFTIRQ import parse_SOFTIRQ, draw_SOFTIRQ
from parse_cluster import *
#from report import report

def load_dataset(filename):
        dataset = []
        for file in filename:
                tmp = []
                with open(file, 'r') as f:
                        for line in f:
                                tmp.append(json.loads(line))
                tmp.pop(0)
                dataset.append(tmp)
        return dataset

def parse_timestamp(dataset):
        timestamp = []
        for record in dataset:
                timestamp.append(record['timestamp'])
        timebase = timestamp[0]
        for i in range(len(timestamp)):
                timestamp[i] -= timebase

        return timestamp

def update_sysdata(dataset, pids, timestamp):
        data = {}
        sys = parse_SYS(dataset)
        sys_data = {"CPU": sys}
        data.update(sys_data)

        percpu_sys = parse_percpu(dataset)
        percpu_usage = parse_taskusage_percpu(dataset)

        nr_disk, disk_name, per_disk = parse_DSK(dataset)
        dsk_data = {"DSK": per_disk}
        data.update(dsk_data)

        psi = parse_PSI(dataset)
        if psi is not None:
                psi_data = {"PSI": psi}
                data.update(psi_data)

        if pids is not None:
                prc = parse_PRC(dataset, pids)
                prm = parse_PRM(dataset, pids)
                prd = parse_PRD(dataset, pids, timestamp)
                prn = parse_PRN(dataset, timestamp, pids)

                prc_data = {"PRC": prc}
                prm_data = {"PRM": prm}
                prd_data = {"PRD": prd}
                prn_data = {"PRN": prn}

                data.update(prc_data)
                data.update(prm_data)
                data.update(prd_data)
                data.update(prn_data)
        else:
                prc = None
                prm = None
                prd = None
                prn = None

        softirq = parse_SOFTIRQ(dataset)
        return data, percpu_sys, percpu_usage, sys, nr_disk, disk_name, per_disk, psi, softirq, prc, prm, prd, prn

def parse_all(dataset_before, pids_before, dataset_after, pids_after, interval):
        proc_info_before, proc_info_after = [], []
        if pids_before is not None and pids_after is not None:
                parse_PRG(dataset_before, 'before')
                parse_PRG(dataset_after, 'after')
                for pid in pids_before:
                        proc_info_before.append([pid, get_ProcName(pid, 'before')])
                for pid in pids_after:
                        proc_info_after.append([pid, get_ProcName(pid, 'after')])
        if len(dataset_before) != len(dataset_after):
                print('Warn: The number of sampling points is different before and after migration')
                print('      Align both using less length')
                print('{}:{}'.format(len(dataset_before), len(dataset_after)))
                high = min(len(dataset_before), len(dataset_after))
                dataset_before = dataset_before[0: high]
                dataset_after = dataset_after[0: high]
                print('{}:{}'.format(len(dataset_before), len(dataset_after)))

        timestamp = parse_timestamp(dataset_before)
        tick = timestamp[-1]/(len(timestamp)-1)
        if interval is not None:
                start = (interval[0]//tick)*tick
                end = ((interval[1]+tick)//tick)*tick
                if start < 0: start = 0
                if end > timestamp[-1]: end = timestamp[-1]
                if start > timestamp[-1] or end < 0:
                        print('please input json file!')
                        exit(-1)
                start = int(start/tick)
                end = int(end/tick)
                dataset_before = dataset_before[start:end]
                dataset_after = dataset_after[start:end]
                timestamp = timestamp[start:end]

        if len(timestamp) < 5:
                print("too few samples!")
                exit(-1)
        
        data_before, percpu_sys_before, percpu_usage_before, sys_before, nr_disk_before, disk_name_before, \
        per_disk_before, psi_before, softirq_before, prc_before, \
        prm_before, prd_before, prn_before = update_sysdata(dataset_before, pids_before, timestamp)

        data_after, percpu_sys_after, percpu_usage_after, sys_after, nr_disk_after, disk_name_after, \
        per_disk_after, psi_after, softirq_after, prc_after, \
        prm_after, prd_after, prn_after = update_sysdata(dataset_after, pids_after, timestamp)

        subprocess.run('rm -rf output && mkdir -p output/before output/after', shell=True)

        # draw_sys(timestamp, sys_before, sys_after)
        # draw_percpu(percpu_sys_before, percpu_sys_after)
        # draw_taskusage_percpu(percpu_usage_before, percpu_usage_after)
        # draw_dsk(timestamp, per_disk_before, disk_name_before, nr_disk_before, per_disk_after, disk_name_after, nr_disk_after)
        # draw_psi(timestamp, psi_before, psi_after)
        # draw_SOFTIRQ(timestamp, softirq_before, softirq_after)

        # if pids_before is not None and pids_after is not None:
        #         draw_PRC(timestamp, prc_before, pids_before, prc_after, pids_after)
        #         draw_PRM(timestamp, prm_before, pids_before, prm_after, pids_after)
        #         draw_PRD(timestamp, prd_before, pids_before, prd_after, pids_after)
        #         draw_PRN(timestamp, prn_before, pids_before, prn_after, pids_after)   

        return nr_disk_before, disk_name_before, data_before, proc_info_before, \
               nr_disk_after, disk_name_after, data_after, proc_info_after

def parse_cluster(dataset_before, dataset_after, interval):
        if len(dataset_before) != len(dataset_after):
                print('Error: len(dataset_before) != len(dataset_after)')
                sys.exit(-1)
        else:
                nr_node = len(dataset_before)
        
        high = []
        for idx in range(nr_node):
                if len(dataset_before[idx]) != len(dataset_after[idx]):
                        print('Warn: The number of sampling points is different before and after migration')
                        print('      Align both using less length')
                        print('{}:{}'.format(len(dataset_before[idx]), len(dataset_after[idx])))
                        high.append(min(len(dataset_before[idx]), len(dataset_after[idx])))
        align = len(dataset_before[0]) if len(high) == 0 else min(high)
        for idx in range(nr_node):
                dataset_before[idx] = dataset_before[idx][0: align]
                dataset_after[idx] = dataset_after[idx][0: align]
                # print('{}:{}'.format(len(dataset_before[idx]), len(dataset_after[idx])))

        timestamp = parse_timestamp(dataset_before[0])
        tick = timestamp[-1]/(len(timestamp)-1)
        if interval is not None:
                start = (interval[0]//tick)*tick
                end = ((interval[1]+tick)//tick)*tick
                if start < 0: start = 0
                if end > timestamp[-1]: end = timestamp[-1]
                if start > timestamp[-1] or end < 0:
                        print('please input json file!')
                        exit(-1)
                start = int(start/tick)
                end = int(end/tick)
                for idx in range(nr_node):
                        dataset_before[idx] = dataset_before[idx][start:end]
                        dataset_after[idx] = dataset_after[idx][start:end]
                timestamp = timestamp[start:end]

        if len(timestamp) < 5:
                print("too few samples!")
                exit(-1)

        hostname = parse_hostname(args)

        subprocess.run('rm -rf before after && mkdir before after', shell=True)
        
        sysdata_before, sysdata_after = [], []
        diskinfo_before, diskinfo_after = [], []
        for idx in range(nr_node):
                sysdata_before.append(parse_SYS(dataset_before[idx]))
                sysdata_after.append(parse_SYS(dataset_after[idx]))
                diskinfo_before.append(parse_DSK(dataset_before[idx]))
                diskinfo_after.append(parse_DSK(dataset_after[idx]))
        
        draw_cluster_cpuinfo(timestamp, sysdata_before, sysdata_after, hostname)
        draw_cluster_meminfo(timestamp, sysdata_before, sysdata_after, hostname)
        draw_cluster_netinfo(timestamp, sysdata_before, sysdata_after, hostname)
        draw_cluster_dskinfo(timestamp, diskinfo_before, diskinfo_after, hostname)

# def draw_table(nr_disk, nr_pid, pids_before, pids_after, disk_name_before, disk_name_after, data_before, data_after):
#         param_cnt = 0
#         for i in data_before:
#                 if data_before[i] is None:
#                         continue
#                 if i == 'DSK':
#                     param_cnt += nr_disk * len(data_before[i])
#                 elif (i == 'PRC' or i == 'PRM' or i == 'PRN'):
#                     param_cnt += nr_pid * len(data_before[i])
#                 elif i != 'PRD':
#                     param_cnt += len(data_before[i])

        
#         wb = openpyxl.Workbook()
#         sheet=wb.active

#         sheet['C1'] = 'g7'
#         sheet['D1'] = 'g8'
#         sheet['E1'] = '比例(%)'

#         for i in range(0, param_cnt):
#                 merge_str = 'A{}:A{}'.format(3 * i + 2, 3 * i + 4)
#                 sheet.merge_cells(merge_str)

#         x = 1
#         y = 3
        
#         for i in data_before:
#                 if data_before[i] is None:
#                         continue
#                 for j in data_before[i]:
#                         if (i == 'DSK'):
#                                 for k in range(0, len(disk_name_before)):
#                                         #print('{}-{}_{}: max={}, avg={}, min={}'.format(i, disk_name[k], j, round(np.max(data[i][j][k]), 3), round(np.mean(data[i][j][k]), 3), round(np.min(data[i][j][k]), 3)))
#                                         x += 1
#                                         y -= 1
#                                         sheet.cell(row=x, column=y).value = 'min'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.min(data_before[i][j][k]), 3)
#                                         x += 1
#                                         y -= 2
#                                         sheet.cell(row=x-1, column=y).value = disk_name_before[k] + '_' + j
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = 'avg'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.mean(data_before[i][j][k]), 3)
#                                         x += 1
#                                         y -= 1
#                                         sheet.cell(row=x, column=y).value = 'max'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.max(data_before[i][j][k]), 3)
#                         elif (i == 'PRC' or i == 'PRM' or i =='PRN'):
#                             for k in range(nr_pid):
#                                         x += 1
#                                         y -= 1
#                                         sheet.cell(row=x, column=y).value = 'min'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.min(data_before[i][j][k]), 3)
#                                         x += 1
#                                         y -= 2
#                                         sheet.cell(row=x-1, column=y).value = str(pids_before[k]) + '->' + str(pids_after[k]) + '_' + j
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = 'avg'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.mean(data_before[i][j][k]), 3)
#                                         x += 1
#                                         y -= 1
#                                         sheet.cell(row=x, column=y).value = 'max'
#                                         y += 1
#                                         sheet.cell(row=x, column=y).value = round(np.max(data_before[i][j][k]), 3)
#                         elif (i != 'PRD'):
#                                             x += 1
#                                             y -= 1
#                                             sheet.cell(row=x, column=y).value = 'min'
#                                             y += 1
#                                             sheet.cell(row=x, column=y).value = round(np.min(data_before[i][j]), 3)
#                                             x += 1
#                                             y -= 2
#                                             sheet.cell(row=x-1, column=y).value = j
#                                             y += 1
#                                             sheet.cell(row=x, column=y).value = 'avg'
#                                             y += 1
#                                             sheet.cell(row=x, column=y).value = round(np.mean(data_before[i][j]), 3)
#                                             x += 1
#                                             y -= 1
#                                             sheet.cell(row=x, column=y).value = 'max'
#                                             y += 1
#                                             sheet.cell(row=x, column=y).value = round(np.max(data_before[i][j]), 3)
                                        
        
#         x = 1
#         y = 4

#         for i in data_after:
#                 if data_after[i] is None:
#                         continue
#                 for j in data_after[i]:
#                         if (i == 'DSK'):
#                                 for k in range(0, len(disk_name_after)):
#                                         #print('{}-{}_{}: max={}, avg={}, min={}'.format(i, disk_name[k], j, round(np.max(data[i][j][k]), 3), round(np.mean(data[i][j][k]), 3), round(np.min(data[i][j][k]), 3)))
#                                         x += 1
#                                         sheet.cell(row=x, column=y).value = round(np.min(data_after[i][j][k]), 3)
#                                         sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                         x += 1
#                                         sheet.cell(row=x, column=y).value = round(np.mean(data_after[i][j][k]), 3)
#                                         sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                         x += 1
#                                         sheet.cell(row=x, column=y).value = round(np.max(data_after[i][j][k]), 3)
#                                         sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                         elif (i == 'PRC' or i == 'PRM' or i =='PRN'):
#                             for k in range(nr_pid):
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.min(data_after[i][j][k]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.mean(data_after[i][j][k]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.max(data_after[i][j][k]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                         elif (i != 'PRD'):
#                                 #print('{}-{}:  max={}, avg={}, min={}'.format(i, j, round(np.max(data[i][j]), 3), round(np.mean(data[i][j]), 3), round(np.min(data[i][j]), 3)))
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.min(data_after[i][j]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.mean(data_after[i][j]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100
#                                 x += 1
#                                 sheet.cell(row=x, column=y).value = round(np.max(data_after[i][j]), 3)
#                                 sheet.cell(row=x, column=y+1).value = 0 if sheet.cell(row=x, column=y-1).value == 0 else ((sheet.cell(row=x, column=y).value - sheet.cell(row=x, column=y-1).value) / sheet.cell(row=x, column=y-1).value) * 100

        
#         border = Border(
#         left=Side(border_style="thin", color="FF000000"),
#         right=Side(border_style="thin", color="FF000000"),
#         top=Side(border_style="thin", color="FF000000"),
#         bottom=Side(border_style="thin", color="FF000000")
#         )

#         rows = sheet.max_row
#         cols = sheet.max_column

#         for i in range(1, rows + 1):
#                 for cell in sheet[i]:
#                         cell.alignment = openpyxl.styles.Alignment(
#                                                 horizontal='center',
#                                                 vertical='center',
#                                                 )
#                         cell.border = border

#         sheet.column_dimensions['A'].width = 20
        
#         wb.save('report.xlsx')
        
#         # 打开xlsx文件 
#         wb = xlwings.Book('report.xlsx') 
 
#         # 把xlsx文件保存为pdf格式 
#         wb.to_pdf(path='report.pdf', show=True) 
 
#         # 关闭文件 
#         wb.close()

def avg_min_max_info(data, bits, info, source, factor=1):
        return {'avg':factor*round(np.mean(data).tolist(), bits), 'min':factor*round(np.min(data).tolist(), bits), 'max':factor*round(np.max(data).tolist(), bits), 'info':info, 'source':source}
def __json_table(nr_disk, disk_name, data, stage):
        result = {'CPU':{}, 'MEM':{}, 'DSK':{}, 'NET':{}, 'PSI':{}}

        result['CPU']['SystemTime'] = avg_min_max_info(data['CPU']['stime'], 3, 'CPU内核态运行时间占比. 越大表示CPU在内核态运行时间占比越大', '/proc/stat', factor=100)
        result['CPU']['UserTime'] = avg_min_max_info(data['CPU']['utime'], 3, 'CPU用户态运行时间占比. 越大表示CPU在用户态运行时间占比越大', '/proc/stat', factor=100)
        result['CPU']['NiceTime'] = avg_min_max_info(data['CPU']['ntime'], 3, '若进程nice值大于0. 则将utime统计到ntime, 越大表示nice值大于0的进程时间占比越大', '/proc/stat', factor=100)
        result['CPU']['IdleTime'] = avg_min_max_info(data['CPU']['itime'], 3, 'CPU空闲时间占比. 越大表示CPU空闲时间占比越大', '/proc/stat', factor=100)
        result['CPU']['IOWaitTime'] = avg_min_max_info(data['CPU']['wtime'], 3, 'CPU等待IO时间占比. 越大表示CPU等待IO的时间占比越大', '/proc/stat', factor=100)
        result['CPU']['HardIRQTime'] = avg_min_max_info(data['CPU']['Itime'], 3, 'CPU硬中断耗时占比. 越大表示CPU硬中断时间占比越大', '/proc/stat', factor=100)
        result['CPU']['SoftIRQTime'] = avg_min_max_info(data['CPU']['Stime'], 3, 'CPU软中断耗时占比. 越大表示CPU软中断时间占比越大', '/proc/stat', factor=100)
        result['CPU']['StealTime'] = avg_min_max_info(data['CPU']['steal'], 3, '虚拟化环境中CPU运行在其它OS上的时间. 越大表示CPU运行在其它OS上的时间占比越大', '/proc/stat', factor=100)
        result['CPU']['GuestTime'] = avg_min_max_info(data['CPU']['guest'], 3, 'guest OS运行vCPU的时间. 越大表示guest OS运行vCPU的时间占比越大', '/proc/stat', factor=100)
        result['CPU']['Freq'] = avg_min_max_info(data['CPU']['freq'], 1, 'CPU频率. 越大表示频率越高', '/sys/devices/system/cpu/cpu<x>/cpufreq')
        result['CPU']['FreqPerc'] = avg_min_max_info(data['CPU']['freqperc'], 1, 'CPU频率占比. 越接近100表示CPU频率越接近最大频率', '/sys/devices/system/cpu/cpu<x>/cpufreq')
        result['CPU']['Instr'] = avg_min_max_info(data['CPU']['instr'], 0, 'CPU执行指令数. 越大表示CPU执行指令越多', 'perf_event_open')
        result['CPU']['Cycle'] = avg_min_max_info(data['CPU']['cycle'], 0, 'CPU时钟周期数. 越大表示CPU时钟周期数越多', 'perf_event_open')
        result['CPU']['LoadAvg1min'] = avg_min_max_info(data['CPU']['lavg1'], 0, '1分钟内的系统平均负载(运行队列中状态为R或D的任务数). 越大表示系统负载越高', '/proc/loadavg')
        result['CPU']['LoadAvg5min'] = avg_min_max_info(data['CPU']['lavg5'], 0, '5分钟内的系统平均负载(运行队列中状态为R或D的任务数). 越大表示系统负载越高', '/proc/loadavg')
        result['CPU']['LoadAvg15min'] = avg_min_max_info(data['CPU']['lavg15'], 0, '15分钟内的系统平均负载(运行队列中状态为R或D的任务数). 越大表示系统负载越高', '/proc/loadavg')
        result['CPU']['ContextSwitch'] = avg_min_max_info(data['CPU']['csw'], 0, '启动以来CPU上下文切换总次数', '/proc/stat/ctxt')
        result['CPU']['DevInt'] = avg_min_max_info(data['CPU']['devint'], 0, '启动以来中断总次数', '/proc/stat/intr')

        result['MEM']['CompactStall'] = avg_min_max_info(data['CPU']['compacts'], 0, '系统进行内存规整的次数. 越大表示系统进行内存规整的次数越多,间接反映内存碎片越多', '/proc/vmstat/compact_stall')
        result['MEM']['NumaPageMigrated'] = avg_min_max_info(data['CPU']['numamigs'], 0, 'autonuma发生迁移的页面数. 越大表示页面迁移越多, 即numa balancing消耗越大', '/proc/vmstat/numa_pages_migrated')
        result['MEM']['PageMigrateSucess'] = avg_min_max_info(data['CPU']['migrates'], 0, '成功迁移的普通页面数. 越大表示迁移成功的页面越多(若迁移页面为THP或hugetlb折算为标准页面数)', '/proc/vmstat/pgmigrate_sucess')
        result['MEM']['PageScan'] = avg_min_max_info(data['CPU']['pgscans'], 0, '被扫描的页面数. 越大反映内存碎片化越严重(包括pgscan_kswapd, pgscan_direct, pgscan_direct_throttle, pgscan_anon和pgscan_file)', '/proc/vmstat/pgscan_*')
        result['MEM']['PageOut'] = avg_min_max_info(data['CPU']['pgouts'], 0, '页面换出', '/proc/stat/pgpgout')
        result['MEM']['SwapIn'] = avg_min_max_info(data['CPU']['swins'], 0, '进程地址空间换入. 越大反映系统内存负载越高', '/proc/stat/swap')
        result['MEM']['SwapOut'] = avg_min_max_info(data['CPU']['swouts'], 0, '进程地址空间换出. 越大反映系统内存负载越高', '/proc/stat/swap')
        result['MEM']['SwapTotal'] = avg_min_max_info(data['CPU']['totswap'], 0, '总的可用交换空间(KB)', '/proc/meminfo')
        result['MEM']['SwapFree'] = avg_min_max_info(data['CPU']['freeswap'], 0, '剩余的交换空间(KB)', '/proc/meminfo')
        result['MEM']['SwapCached'] = avg_min_max_info(data['CPU']['swcac'], 0, '存在内存也存在交换文件. 若内存不足, SwapCached可节省IO并提高性能', 'proc/meminfo')
        result['MEM']['OOMKills'] = avg_min_max_info(data['CPU']['oomkills'], 0, '由于OOM被kill的进程数量. 越大反映内存越紧张', '/proc/vmstat/oom_kill')
        result['MEM']['PhysMem'] = avg_min_max_info(data['CPU']['physmem'], 0, '可用物理内存总量(MB)', '/proc/meminfo/MemTotal')
        result['MEM']['FreeMem'] = avg_min_max_info(data['CPU']['freemem'], 0, '空闲内存总量(MB)', '/proc/meminfo/MemFree')
        result['MEM']['CacheMem'] = avg_min_max_info(data['CPU']['cachemem'], 0, 'Cache内存总量(MB). 包括tmpfs和shmem, 不包括SwapCached', '/proc/meminfo/Cached')
        result['MEM']['BufferMem'] = avg_min_max_info(data['CPU']['buffermem'], 0, 'Buffer内存总量(MB)', '/proc/meminfo/Buffers')
        result['MEM']['SlabMem'] = avg_min_max_info(data['CPU']['slabmem'], 0, '内核由Slab分配的内存总量(MB)', '/proc/meminfo/Slab')
        result['MEM']['CacheDirty'] = avg_min_max_info(data['CPU']['cachedrt'], 0, '等待写回硬盘的内存(MB)', '/proc/meminfo/Dirty')
        result['MEM']['SlabReclaim'] = avg_min_max_info(data['CPU']['slabreclaim'], 0, '可回收的Slab内存(MB)', '/proc/meminfo/SReclaimable')
        result['MEM']['ShareMem'] = avg_min_max_info(data['CPU']['shmem'], 0, '共享内存和tmpfs使用的内存(MB). ', '/proc/meminfo/Shmem')
        result['MEM']['HugePageSize'] = avg_min_max_info(data['CPU']['hugepagesz'], 0, '大页大小(KB)', '/proc/meminfo/Hugepagesize')
        result['MEM']['HugePagesTotal'] = avg_min_max_info(data['CPU']['tothugepage'], 0, '大页总数', '/proc/meminfo/HugePages_Total')
        result['MEM']['HugePagesFree'] = avg_min_max_info(data['CPU']['freehugepage'], 0, '空闲大页总数', '/proc/meminfo/HugePages_Free')
        result['MEM']['CommittedAS'] = avg_min_max_info(data['CPU']['committed'], 0, '当前系统分配的内存总量', '/proc/meminfo/committed')
        result['MEM']['CommitLimit'] = avg_min_max_info(data['CPU']['commitlim'], 0, '当前系统可分配的内存', '/proc/memeinfo')

        for i in range(nr_disk):
                tmp = dict()
                tmp['TimeInQueue'] = avg_min_max_info(data['DSK']['avque'][i], 0, '执行IO花费的时间(ms)', '/proc/diskstat')
                tmp['Read'] = avg_min_max_info(data['DSK']['nread'][i], 0, '成功读取的次数', '/proc/diskstat')
                tmp['ReadSector'] = avg_min_max_info(data['DSK']['nrsect'][i], 0, '成功读取的扇区数', '/proc/diskstat')
                tmp['Write'] = avg_min_max_info(data['DSK']['nwrite'][i], 0, '成功写入的次数', '/proc/diskstat')
                tmp['WriteSector'] = avg_min_max_info(data['DSK']['nwsect'][i], 0, '成功写入的扇区数', '/proc/diskstat')
                tmp['Discard'] = avg_min_max_info(data['DSK']['ndiscrd'][i], 0, '成功discard的次数', '/proc/diskstat')
                result['DSK'][disk_name[i]] = tmp

        result['NET']['TCPRecvPackets'] = avg_min_max_info(data['CPU']['rpacketsTCP'], 0, '接收的TCP包', '/proc/net/snmp')
        result['NET']['TCPSendPackets'] = avg_min_max_info(data['CPU']['spacketsTCP'], 0, '发送的TCP包', '/proc/net/snmp')
        result['NET']['TCPActiveOpens'] = avg_min_max_info(data['CPU']['activeOpensTCP'], 0, '主动建连数', '/proc/net/snmp')
        result['NET']['TCPPassiveOpens'] = avg_min_max_info(data['CPU']['passiveOpensTCP'], 0, '被动建连数', '/proc/net/snmp')
        result['NET']['TCPRetransferSegs'] = avg_min_max_info(data['CPU']['retransSegsTCP'], 0, '重传TCP包', '/proc/net/snmp')
        result['NET']['UDPRecvPackets'] = avg_min_max_info(data['CPU']['rpacketsUDP'], 0, '接收的UDP包', '/proc/net/snmp')
        result['NET']['UDPSendPackets'] = avg_min_max_info(data['CPU']['spacketsUDP'], 0, '发送的UDP包', '/proc/net/snmp')
        result['NET']['IPRecvPackets'] = avg_min_max_info(data['CPU']['rpacketsIP'], 0, '接收的IP包', '/proc/net/snmp')
        result['NET']['IPSendPackets'] = avg_min_max_info(data['CPU']['spacketsIP'], 0, '发送的IP包', '/proc/net/snmp')
        result['NET']['IPDecodePackets'] = avg_min_max_info(data['CPU']['dpacketsIP'], 0, '已接收并成功传送到更高协议层的IP包', '/proc/net/snmp')
        result['NET']['IPForwordpackets'] = avg_min_max_info(data['CPU']['fpacketsIP'], 0, '转发的IP包', '/proc/net/snmp')
        result['NET']['ICMPInput'] = avg_min_max_info(data['CPU']['icmpi'], 0, '接收的ICMP包', '/proc/net/snmp')
        result['NET']['ICMPOutput'] = avg_min_max_info(data['CPU']['icmpo'], 0, '发送的ICMP包', '/proc/net/snmp')
        
        if 'PSI' in data:
                result['PSI']['CPUSomeAvg10'] = avg_min_max_info(data['PSI']['cpusome_avg10'], 3, '10秒内有进程等待CPU的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['CPUSomeAvg60'] = avg_min_max_info(data['PSI']['cpusome_avg60'], 3, '60秒内有进程等待CPU的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['CPUSomeAvg300'] = avg_min_max_info(data['PSI']['cpusome_avg300'], 3, '300秒内有进程等待CPU的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['MEMSomeAvg10'] = avg_min_max_info(data['PSI']['memsome_avg10'], 3, '10秒内有进程等待内存的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['MEMSomeAvg60'] = avg_min_max_info(data['PSI']['memsome_avg60'], 3, '60秒内有进程等待内存的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['MEMSomeAvg300'] = avg_min_max_info(data['PSI']['memsome_avg300'], 3, '300秒内有进程等待内存的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['IOSomeAvg10'] = avg_min_max_info(data['PSI']['iosome_avg10'], 3, '60秒内有进程等待IO的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['IOSomeAvg60'] = avg_min_max_info(data['PSI']['iosome_avg60'], 3, '300秒内有进程等待IO的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
                result['PSI']['IOSomeAvg300'] = avg_min_max_info(data['PSI']['iosome_avg300'], 3, '300秒内有进程等待IO的时间占比. 越大表示10秒内CPU负载越高', '/proc/pressure', factor=100)
        
        str_json = json.dumps(result, indent=4)
        with open('output/{}/{}_info.json'.format(stage, stage), "w") as f:
                f.write(str_json)

def json_table(nr_disk_before, nr_disk_after, disk_name_before, disk_name_after, data_before, data_after):
        __json_table(nr_disk_before, disk_name_before, data_before, 'before')
        __json_table(nr_disk_after, disk_name_after, data_after, 'after')

def help():
        pass

if __name__ == '__main__':
        parser =  argparse.ArgumentParser()
        parser.add_argument('--before', '-b', type=str, nargs='+', help='assign json file before migration')
        parser.add_argument('--after', '-a', type=str, nargs='+', help='assign json file after migration')
        parser.add_argument('--list', type=str, help='list all process, cpu, disks\'s infomation')
        parser.add_argument('--pid_before', type=int, nargs='+', help='assign the process ID which before migration')
        parser.add_argument('--pid_after', type=int, nargs='+', help='assign the process ID which after migration')
        parser.add_argument('--interval', type=int, nargs='+', help='assign the interval of time to be analyzed. format: --interval start end')
        
        args = parser.parse_args()

        if args.list is not None:
                parse_PRG(load_dataset([args.list])[0])
                show_ProcInfo() #list all task's infomation
                exit(0)

        if args.before is None or args.after is None:
                print('please input json file!')
                exit(-1)

        if args.interval is not None and len(args.interval) != 2:
                print('please input correct time interval!')
                exit(-1)  
        if len(args.before) == 1 and len(args.after) == 1:
                nr_disk_before, disk_name_before, data_before, proc_info_before, \
                nr_disk_after, disk_name_after, data_after, proc_info_after = \
                parse_all(load_dataset(args.before)[0], args.pid_before, load_dataset(args.after)[0], args.pid_after, args.interval)

                json_table(nr_disk_before, nr_disk_after, disk_name_before, disk_name_after, data_before, data_after)

        #         nr_pids = len(args.pid_before) if args.pid_before is not None and args.pid_after is not None else 0
        #         draw_table(nr_disk_before, nr_pids, args.pid_before, args.pid_after, disk_name_before, disk_name_after, data_before, data_after)
                
        #         report(args, disk_name_before, disk_name_after, proc_info_before, proc_info_after)
        # else:
        #         parse_cluster(load_dataset(args.before), load_dataset(args.after), args.interval)
        #         report(args)
