#!/bin/python3

import sys
#import matplotlib.pyplot as plt
#from matplotlib import ticker
import numpy as np
from tools import align

def get_total_cputime(dataset):
        interval = dataset[1]['timestamp']-dataset[0]['timestamp']
        nrcpu = dataset[0]['CPU']['nrcpu']
        return nrcpu*interval

def parse_SYS(dataset):
    clk_tck = dataset[0]['clktick']
    total_cputime = get_total_cputime(dataset)
    SIZE_KB = 1024
    SIZE_MB = 1024 * 1024
    sys = dict()

    #CPU
    stime = []
    utime = []
    ntime = []
    itime = []
    wtime = []
    Itime = []
    Stime = []
    steal = []
    guest = []
    freq = []
    freqperc = []
    instr = []
    cycle = []

    #CPL
    lavg1 = []
    lavg5 = []
    lavg15 = []
    csw = []
    devint = []

    #PAG
    compacts = []
    numamigs = []
    migrates = []
    pgscans = []
    allocstall = []
    pgins = []
    pgouts = []
    swins = []
    swouts = []
    oomkills = []

    #MEM
    physmem = []
    freemem = []
    cachemem = []
    buffermem = []
    slabmem = []
    cachedrt = []
    slabreclaim = []
    vmwballoon = []
    shmem = []
    shmrss = []
    shmswp = []
    hugepagesz = []
    tothugepage = []
    freehugepage = []

    #NET
    rpacketsTCP = []
    spacketsTCP = []
    activeOpensTCP = []
    passiveOpensTCP = []
    retransSegsTCP = []
    rpacketsUDP = []
    spacketsUDP = []
    rpacketsIP = []
    spacketsIP = []
    dpacketsIP = []
    fpacketsIP = []
    icmpi = []
    icmpo = []
    
    #SWAP
    totswap = []
    freeswap = []
    swcac = []
    committed = []
    commitlim = []

    for record in dataset:
        stime.append(record['CPU']['stime'] / clk_tck)
        utime.append(record['CPU']['utime'] / clk_tck)
        ntime.append(record['CPU']['ntime'] / clk_tck)
        itime.append(record['CPU']['itime'] / clk_tck)
        wtime.append(record['CPU']['wtime'] / clk_tck)
        Itime.append(record['CPU']['Itime'] / clk_tck)
        Stime.append(record['CPU']['Stime'] / clk_tck)
        steal.append(record['CPU']['steal'])
        guest.append(record['CPU']['guest'])
        freq.append(record['CPU']['freq'])
        freqperc.append(record['CPU']['freqperc'])
        instr.append(record['CPU']['instr'])
        cycle.append(record['CPU']['cycle'])

        lavg1.append(record['CPL']['lavg1'])
        lavg5.append(record['CPL']['lavg5'])
        lavg15.append(record['CPL']['lavg15'])
        csw.append(record['CPL']['csw'])
        devint.append(record['CPL']['devint'])

        compacts.append(record['PAG']['compacts'])
        numamigs.append(record['PAG']['numamigs'])
        migrates.append(record['PAG']['migrates'])
        pgscans.append(record['PAG']['pgscans'])
        allocstall.append(record['PAG']['allocstall'])
        pgins.append(record['PAG']['pgins'])
        pgouts.append(record['PAG']['pgouts'])
        swins.append(record['PAG']['swins'])
        swouts.append(record['PAG']['swouts'])
        oomkills.append(record['PAG']['oomkills'])

        physmem.append(record['MEM']['physmem'] / SIZE_MB)
        freemem.append(record['MEM']['freemem'] / SIZE_MB)
        cachemem.append(record['MEM']['cachemem'] / SIZE_MB)
        buffermem.append(record['MEM']['buffermem'] / SIZE_MB)
        slabmem.append(record['MEM']['slabmem'] / SIZE_MB)
        cachedrt.append(record['MEM']['cachedrt'] / SIZE_MB)
        slabreclaim.append(record['MEM']['slabreclaim'] / SIZE_MB)
        vmwballoon.append(record['MEM']['vmwballoon'])
        shmem.append(record['MEM']['shmem'] / SIZE_MB)
        shmrss.append(record['MEM']['shmrss'] / SIZE_MB)
        shmswp.append(record['MEM']['shmswp'] / SIZE_MB)
        hugepagesz.append(record['MEM']['hugepagesz'] / SIZE_MB)
        tothugepage.append(record['MEM']['tothugepage'])
        freehugepage.append(record['MEM']['freehugepage'])

        rpacketsTCP.append(record['NET_GENERAL']['rpacketsTCP'])
        spacketsTCP.append(record['NET_GENERAL']['spacketsTCP'])
        activeOpensTCP.append(record['NET_GENERAL']['activeOpensTCP'])
        passiveOpensTCP.append(record['NET_GENERAL']['passiveOpensTCP'])
        retransSegsTCP.append(record['NET_GENERAL']['retransSegsTCP'])
        rpacketsUDP.append(record['NET_GENERAL']['rpacketsUDP'])
        spacketsUDP.append(record['NET_GENERAL']['spacketsUDP'])
        rpacketsIP.append(record['NET_GENERAL']['rpacketsIP'])
        spacketsIP.append(record['NET_GENERAL']['spacketsIP'])
        dpacketsIP.append(record['NET_GENERAL']['dpacketsIP'])
        fpacketsIP.append(record['NET_GENERAL']['fpacketsIP'])
        icmpi.append(record['NET_GENERAL']['icmpi'])
        icmpo.append(record['NET_GENERAL']['icmpo'])

        totswap.append(record['SWP']['totswap'])
        freeswap.append(record['SWP']['freeswap'])
        swcac.append(record['SWP']['swcac'])
        committed.append(record['SWP']['committed'])
        commitlim.append(record['SWP']['commitlim'])

    sys['stime'] = np.array(stime)/total_cputime #convert to percentage
    sys['utime'] = np.array(utime)/total_cputime #convert to percentage
    sys['ntime'] = np.array(ntime)/total_cputime #convert to percentage
    sys['itime'] = np.array(itime)/total_cputime #convert to percentage
    sys['wtime'] = np.array(wtime)/total_cputime #convert to percentage
    sys['Itime'] = np.array(Itime)/total_cputime #convert to percentage
    sys['Stime'] = np.array(Stime)/total_cputime #convert to percentage
    sys['steal'] = np.array(steal)/total_cputime
    sys['guest'] = np.array(guest)/total_cputime
    sys['freq'] = freq
    sys['freqperc'] = freqperc
    sys['instr'] = instr
    sys['cycle'] = cycle

    sys['lavg1'] = lavg1
    sys['lavg5'] = lavg5
    sys['lavg15'] = lavg15
    sys['csw'] = csw
    sys['devint'] = devint

    sys['compacts'] = compacts
    sys['numamigs'] = numamigs
    sys['migrates'] = migrates
    sys['pgscans'] = pgscans
    sys['pgouts'] = pgouts
    sys['swins'] = swins
    sys['swouts'] = swouts
    sys['oomkills'] = oomkills

    sys['physmem'] = physmem
    sys['freemem'] = freemem
    sys['cachemem'] = cachemem
    sys['buffermem'] = buffermem
    sys['slabmem'] = slabmem
    sys['cachedrt'] = cachedrt
    sys['slabreclaim'] = slabreclaim
    sys['vmwballoon'] = vmwballoon
    sys['shmem'] = shmem
    sys['shmrss'] = shmrss
    sys['shmswp'] = shmswp
    sys['hugepagesz'] = hugepagesz
    sys['tothugepage'] = tothugepage
    sys['freehugepage'] = freehugepage

    sys['rpacketsTCP'] = rpacketsTCP
    sys['spacketsTCP'] = spacketsTCP
    sys['activeOpensTCP'] = activeOpensTCP
    sys['passiveOpensTCP'] = passiveOpensTCP
    sys['retransSegsTCP'] = retransSegsTCP
    sys['rpacketsUDP'] = rpacketsUDP
    sys['spacketsUDP'] = spacketsUDP
    sys['rpacketsIP'] = rpacketsIP
    sys['spacketsIP'] = spacketsIP
    sys['dpacketsIP'] = dpacketsIP
    sys['fpacketsIP'] = fpacketsIP
    sys['icmpi'] = icmpi
    sys['icmpo'] = icmpo

    sys['totswap'] = totswap
    sys['freeswap'] = freeswap
    sys['swcac'] = swcac
    sys['committed'] = committed
    sys['commitlim'] = commitlim

    return sys

def parse_percpu(dataset):
    clk_tck = dataset[0]['clktick']
    nr_cpu = dataset[0]['CPU']['nrcpu']
    total_percputime = dataset[-1]['timestamp']-dataset[0]['timestamp']
    percpu_info = {'stime': [0 for i in range(nr_cpu)], \
                   'utime': [0 for i in range(nr_cpu)], \
                   'ntime': [0 for i in range(nr_cpu)], \
                   'itime': [0 for i in range(nr_cpu)], \
                   'wtime': [0 for i in range(nr_cpu)], \
                   'Itime': [0 for i in range(nr_cpu)], \
                   'Stime': [0 for i in range(nr_cpu)]}

    for record in dataset:
        for cpu in record['cpu']:
            percpu_info['stime'][cpu['cpuid']] += (cpu['stime']/clk_tck)/total_percputime
            percpu_info['utime'][cpu['cpuid']] += (cpu['utime']/clk_tck)/total_percputime
            percpu_info['ntime'][cpu['cpuid']] += (cpu['ntime']/clk_tck)/total_percputime
            percpu_info['itime'][cpu['cpuid']] += (cpu['itime']/clk_tck)/total_percputime
            percpu_info['wtime'][cpu['cpuid']] += (cpu['wtime']/clk_tck)/total_percputime
            percpu_info['Itime'][cpu['cpuid']] += (cpu['Itime']/clk_tck)/total_percputime
            percpu_info['Stime'][cpu['cpuid']] += (cpu['Stime']/clk_tck)/total_percputime

    return percpu_info

def parse_taskusage_percpu(dataset):
        proc_info = {}
        for record in dataset:
                for prg in record['PRG']:
                        if prg['pid'] not in proc_info:
                                proc_info[prg['pid']] = (prg['name'], prg['cmdline'], prg['isproc'])
        clk_tck = dataset[0]['clktick']
        nr_cpu = dataset[0]['CPU']['nrcpu']
        tmp = [{} for _ in range(nr_cpu)]
        taskusage = [[] for _ in range(nr_cpu)]
        cpus = set()
        map_cpu = dict()
        id = 0
        for record in dataset:
                for proc in record['PRC']:
                      if proc['curcpu'] == -1:
                            continue     #-1 -> exited
                      cpus.add(proc['curcpu'])
        for item in sorted(list(cpus)):
              map_cpu[item] = id
              id += 1
        for record in dataset:
                for proc in record['PRC']:
                        if proc['pid'] in proc_info:
                                if proc['curcpu'] == -1:
                                      continue
                                usage = (proc['stime'] + proc['utime'])/clk_tck #convert to second
                                if proc['pid'] in tmp[map_cpu[proc['curcpu']]]:
                                        tmp[map_cpu[proc['curcpu']]][proc['pid']] += usage
                                else:
                                        tmp[map_cpu[proc['curcpu']]][proc['pid']] = usage
        for id in range(nr_cpu):
                sorted_dict = dict(sorted(tmp[id].items(), key=lambda x: x[1], reverse=True))
                nr_task = 5
                for key,value in sorted_dict.items():
                        taskusage[id].append((key, round(value, 2), proc_info[key]))
                        nr_task -= 1
                        if nr_task == 0: break
        return taskusage

def __draw_taskusage_percpu(usage, stage):
        nr_cpu = len(usage)
        col_lable = ['NO.1', 'N0.2', 'NO.3', 'NO.4', 'NO.5']
        row_lable = ['CPU#{}'.format(i) for i in range(nr_cpu)]
        items = []
        for id in range(nr_cpu):
                tmp = []
                for val in usage[id]:
                        format_val = '{}-{}'.format(val[0], val[2][0])
                        tmp.append(format_val)
                items.append(tmp)
        plt.figure(dpi=300, figsize=(8, 6))
        plt.axis('off')
        plt.table(cellText=items, colLabels=col_lable, rowLabels=row_lable, cellLoc='center', rowLoc='center', loc='center')
        plt.savefig('{}/TaskUsage.jpg'.format(stage))
        plt.close()

def draw_taskusage_percpu(usage_before, usage_after):
        __draw_taskusage_percpu(usage_before, 'before')
        __draw_taskusage_percpu(usage_after, 'after')

def draw_cpu_bar(data, offset, utils, nr_cpu, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('Per-CPU Utils')
    plt.ticklabel_format(style='plain')
    plt.xlabel('cpu')
    plt.ylabel('utils %')
    plt.xticks(rotation = 45)
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1, decimals=1))
    xlabels = ['cpu{}'.format(i) for i in range(nr_cpu)]
    for i in range(len(utils)):
        plt.bar(xlabels, data[utils[i]], bottom=offset[i], label=utils[i])
    plt.legend()
    plt.savefig('{}/Per-CPU_Utils.jpg'.format(stage))
    plt.close()

def draw_percpu(data_before, data_after):
    if len(data_before) != len(data_after):
        exit(-1)
    nr_utils = len(data_before)
    nr_cpu = len(data_before['stime'])
    utils = ['stime', 'utime', 'ntime', 'itime', 'wtime', 'Itime', 'Stime']
    offset_before = [[0 for i in range(nr_cpu)] for j in range(nr_utils)]
    offset_after = [[0 for i in range(nr_cpu)] for j in range(nr_utils)]
    for i in range(1, nr_utils):
        offset_before[i] = np.sum([offset_before[i-1], data_before[utils[i-1]]], axis=0).tolist()
        offset_after[i] = np.sum([offset_after[i-1], data_after[utils[i-1]]], axis=0).tolist()
    draw_cpu_bar(data_before, offset_before, utils, nr_cpu, 'before')
    draw_cpu_bar(data_after, offset_after, utils, nr_cpu, 'after')

def draw_cpu_utils(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('CPU Utils\nutime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%  |  stime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%  |  itime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%\n\
               ntime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%  |  wtime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%  |  Itime Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%  |  Stime Min: {:.1f}% Max: Avg: {:.1f}%'\
               .format(100*np.min(data['utime']), 100*np.max(data['utime']), 100*np.mean(data['utime']),\
               100*np.min(data['stime']), 100*np.max(data['stime']), 100*np.mean(data['stime']),\
               100*np.min(data['itime']), 100*np.max(data['itime']), 100*np.mean(data['itime']),\
               100*np.min(data['ntime']), 100*np.max(data['ntime']), 100*np.mean(data['ntime']),\
               100*np.min(data['wtime']), 100*np.max(data['wtime']), 100*np.mean(data['wtime']),\
               100*np.min(data['Itime']), 100*np.max(data['Itime']), 100*np.mean(data['Itime']),\
               100*np.min(data['Stime']), 100*np.max(data['Stime']), 100*np.mean(data['Stime'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('utils (%)')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['utime'], 'k-', linewidth=1)
    plt.plot(timestamp, data['stime'], 'k--', linewidth=1)
    plt.plot(timestamp, data['ntime'], 'g-', linewidth=1)
    plt.plot(timestamp, data['itime'], 'g--', linewidth=1)
    plt.plot(timestamp, data['wtime'], 'r-', linewidth=1)
    plt.plot(timestamp, data['Itime'], 'r--', linewidth=1)
    plt.plot(timestamp, data['Stime'], 'b-', linewidth=1)
    plt.legend(['utime', 'stime', 'ntime', 'itime', 'wtime', 'Itime', 'Stime'])
    plt.savefig('{}/CPU_time.jpg'.format(stage))
    plt.close()

def draw_cpu_loadavg(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('CPU Load Avg')
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('CPU load avg')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['lavg1'], 'b-', linewidth=1)
    plt.plot(timestamp, data['lavg5'], 'b--', linewidth=1)
    plt.plot(timestamp, data['lavg15'], 'r-', linewidth=1)
    plt.legend(['lavg1', 'lavg5', 'lavg15'])
    plt.savefig('{}/CPU_Load_Avg.jpg'.format(stage))
    plt.close()

def draw_mem_utils(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('MEM Utils')
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('mem utils (MB)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['physmem'], 'k-', linewidth=1)
    plt.plot(timestamp, data['freemem'], 'k--', linewidth=1)
    plt.plot(timestamp, data['cachemem'], 'g-', linewidth=1)
    plt.plot(timestamp, data['buffermem'], 'g--', linewidth=1)
    plt.plot(timestamp, data['slabmem'], 'r-', linewidth=1)
    plt.plot(timestamp, data['cachedrt'], 'r--', linewidth=1)
    plt.plot(timestamp, data['slabreclaim'], 'b-', linewidth=1)
    plt.legend(['physmem', 'freemem', 'cachemem', 'buffermem', 'slabmem', 'cachedrt', 'slabreclaim'])
    plt.savefig('{}/MEM_Utils.jpg'.format(stage))
    plt.close()

def draw_net_stat(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('NET Stats\nTCP_send Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  TCP_recv Min: {:.1f} Max:{:.1f} Avg: {:.1f}  |  UDP_send Min: {:.1f} Max: {:.1f} Avg: {:.1f}  \n\
               UDP_recv Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  TCP_activeopen Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  TCP_passiveopen Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  TCP_retrans Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
               np.min(data['spacketsTCP']), np.max(data['spacketsTCP']), np.mean(data['spacketsTCP']),\
               np.min(data['rpacketsTCP']), np.max(data['rpacketsTCP']), np.mean(data['rpacketsTCP']),\
               np.min(data['spacketsUDP']), np.max(data['spacketsUDP']), np.mean(data['spacketsUDP']),\
               np.min(data['rpacketsUDP']), np.max(data['rpacketsUDP']), np.mean(data['rpacketsUDP']),\
               np.min(data['activeOpensTCP']), np.max(data['activeOpensTCP']), np.mean(data['activeOpensTCP']),\
               np.min(data['passiveOpensTCP']), np.max(data['passiveOpensTCP']), np.mean(data['passiveOpensTCP']),\
               np.min(data['retransSegsTCP']), np.max(data['retransSegsTCP']), np.mean(data['retransSegsTCP'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('packets')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['rpacketsTCP'], 'k-', linewidth=1)
    plt.plot(timestamp, data['spacketsTCP'], 'k--', linewidth=1)
    plt.plot(timestamp, data['activeOpensTCP'], 'g-', linewidth=1)
    plt.plot(timestamp, data['passiveOpensTCP'], 'g--', linewidth=1)
    plt.plot(timestamp, data['retransSegsTCP'], 'r-', linewidth=1)
    plt.plot(timestamp, data['rpacketsUDP'], 'r--', linewidth=1)
    plt.plot(timestamp, data['spacketsUDP'], 'b-', linewidth=1)
    plt.legend(['TCP_recv', 'TCP_send', 'TCP_activeopen', 'TCP_passiveopen', 'TCP_retrans', 'UDP_recv', 'UDP_send'])
    plt.savefig('{}/NET_Stats.jpg'.format(stage))
    plt.close()

def draw_sys(timestamp, data_before, data_after):
    timestamp = timestamp
    plt.figure(dpi=300, figsize=(16,9))

    low = min(np.min(data_before['utime']), np.min(data_before['stime']), \
              np.min(data_before['itime']), np.min(data_before['ntime']), \
              np.min(data_before['wtime']), np.min(data_before['Itime']), \
              np.min(data_before['Stime']), np.min(data_after['utime']), \
              np.min(data_after['stime']), np.min(data_after['itime']), \
              np.min(data_after['ntime']), np.min(data_after['wtime']), \
              np.min(data_after['Itime']), np.min(data_after['Stime']))
    high = max(np.max(data_before['utime']), np.max(data_before['stime']), \
              np.max(data_before['itime']), np.max(data_before['ntime']), \
              np.max(data_before['wtime']), np.max(data_before['Itime']), \
              np.max(data_before['Stime']), np.max(data_after['utime']), \
              np.max(data_after['stime']), np.max(data_after['itime']), \
              np.max(data_after['ntime']), np.max(data_after['wtime']), \
              np.max(data_after['Itime']), np.max(data_after['Stime']))
    draw_cpu_utils(timestamp, data_before, (low, high), 'before')
    draw_cpu_utils(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['lavg1']), np.min(data_before['lavg5']), \
              np.min(data_before['lavg15']), np.min(data_after['lavg1']), \
              np.min(data_after['lavg5']), np.min(data_after['lavg15']))
    high = max(np.max(data_before['lavg1']), np.max(data_before['lavg5']), \
              np.max(data_before['lavg15']), np.max(data_after['lavg1']), \
              np.max(data_after['lavg5']), np.max(data_after['lavg15']))    
    draw_cpu_loadavg(timestamp, data_before, (low, high), 'before')
    draw_cpu_loadavg(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['physmem']), np.min(data_before['freemem']), \
              np.min(data_before['cachemem']), np.min(data_before['buffermem']), \
              np.min(data_before['slabmem']), np.min(data_before['cachedrt']), \
              np.min(data_before['slabreclaim']), np.min(data_after['physmem']), \
              np.min(data_after['freemem']), np.min(data_after['cachemem']), \
              np.min(data_after['buffermem']), np.min(data_after['slabmem']), \
              np.min(data_after['cachedrt']), np.min(data_after['slabreclaim']))
    high = max(np.max(data_before['physmem']), np.max(data_before['freemem']), \
              np.max(data_before['cachemem']), np.max(data_before['buffermem']), \
              np.max(data_before['slabmem']), np.max(data_before['cachedrt']), \
              np.max(data_before['slabreclaim']), np.max(data_after['physmem']), \
              np.max(data_after['freemem']), np.max(data_after['cachemem']), \
              np.max(data_after['buffermem']), np.max(data_after['slabmem']), \
              np.max(data_after['cachedrt']), np.max(data_after['slabreclaim']))
    draw_mem_utils(timestamp, data_before, (low, high), 'before')
    draw_mem_utils(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['rpacketsTCP']), np.min(data_before['spacketsTCP']), \
              np.min(data_before['activeOpensTCP']), np.min(data_before['passiveOpensTCP']), \
              np.min(data_before['retransSegsTCP']), np.min(data_before['rpacketsUDP']), \
              np.min(data_before['spacketsUDP']), np.min(data_after['rpacketsTCP']), \
              np.min(data_after['spacketsTCP']), np.min(data_after['activeOpensTCP']), \
              np.min(data_after['passiveOpensTCP']), np.min(data_after['retransSegsTCP']), \
              np.min(data_after['rpacketsUDP']), np.min(data_after['spacketsUDP']))
    high = max(np.max(data_before['rpacketsTCP']), np.max(data_before['spacketsTCP']), \
              np.max(data_before['activeOpensTCP']), np.max(data_before['passiveOpensTCP']), \
              np.max(data_before['retransSegsTCP']), np.max(data_before['rpacketsUDP']), \
              np.max(data_before['spacketsUDP']), np.max(data_after['rpacketsTCP']), \
              np.max(data_after['spacketsTCP']), np.max(data_after['activeOpensTCP']), \
              np.max(data_after['passiveOpensTCP']), np.max(data_after['retransSegsTCP']), \
              np.max(data_after['rpacketsUDP']), np.max(data_after['spacketsUDP']))
    draw_net_stat(timestamp, data_before, (low, high), 'before')
    draw_net_stat(timestamp, data_after, (low, high), 'after')
