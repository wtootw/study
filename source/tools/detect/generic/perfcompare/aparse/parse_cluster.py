#!/bin/python3

#import matplotlib.pyplot as plt
#from matplotlib import ticker
import numpy as np
import sys
from tools import align

cputime_toname = {'utime':'User_Time', 'stime':'System_Time', 'ntime':'Nice_Time', 'itime':'Idle_Time', 'wtime': 'IOWait_Time', 'Itime': 'HardIRQ_Time', 'Stime':'SoftIRQ_Time'}
cpuloadavg_toname = {'lavg1':'LoadAvg_1min', 'lavg5':'LoadAvg_5min', 'lavg15':'LoadAvg_15min'}

mem_toname = {'physmem':'Physical', 'freemem':'Free', 'cachemem':'Cache', 'buffermem':'Buffer', 'slabmem':'Slab', 'cachedrt':'Cache_Dirty', 'slabreclaim':'Slab_Reclaim'}

disk_toname = {'nread':'IOPS(read)', 'nwrite':'IOPS(write)', 'ndiscrd':'IOPS(discard)', 'nrsect':'BandWidth(read)', 'nwsect':'BandWidth(write)'}
disk_toylabel = {'nread': 'IOPS', 'nwrite':'IOPS', 'ndiscrd':'IOPS', 'nrsect':'BandWidth (MB/s)', 'nwsect':'BandWidth (MB/s)'}

net_toname = {'rpacketsTCP':'TCP_Recv_PPS', 'spacketsTCP':'TCP_Send_PPS', 'activeOpensTCP':'TCP_Active_Open', 'passiveOpensTCP':'TCP_Passive_Open',
              'retransSegsTCP':'TCP_Retrans_Seg', 'rpacketsUDP':'UDP_Recv_PPS', 'spacketsUDP':'UDP_Send_PPS'}

def format_data(data, label):
        result = []
        result.append(data[0][label])
        for idx in range(1, len(data)):
                result.append(np.sum([result[idx-1], data[idx][label]], axis=0))
        return result

def format_diskinfo(data, label):
        result = []
        boundary = [0 for _ in range(len(data[0][2][label][0]))]
        for node in range(len(data)):
                tmp = []
                for idx in range(data[node][0]):
                        boundary = np.sum([boundary, data[node][2][label][idx]], axis=0).tolist()
                        tmp.append(boundary)
                result.append(tmp)
        return result

def __draw_info(timestamp, data, ylim, stage, title, ylabl, ispercentage, hostname):
        data.append([0 for _ in range(len(data[0]))])
        plt.figure(dpi=300, figsize=(16,9))
        plt.title(title)
        plt.ticklabel_format(style='plain')
        if ispercentage == True:
                plt.ticklabel_format(style='plain')
                plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1, decimals=1))
        plt.xlabel('time (s)')
        plt.ylabel(ylabl)
        plt.ylim(align(ylim, True))
        plt.grid(linestyle = '--')
        for idx in range(len(data)-1):
                plt.plot(timestamp, data[idx], 'k', linewidth=1)
                plt.fill_between(timestamp, data[idx-1], data[idx], alpha=0.2, label=hostname[stage][idx])
        plt.legend()
        plt.savefig("{}/{}.jpg".format(stage, title))
        plt.close()

def __draw_disk(timestamp, data, ylim, stage, title, ylabl, hostname):
        data.append([[0 for _ in range(len(data[0][0]))] for _ in range(len(data[0]))])
        plt.figure(dpi=300, figsize=(16,9))
        plt.ticklabel_format(style='plain')
        plt.title(title)
        plt.xlabel('time (s)')
        plt.ylabel(ylabl)
        plt.ylim(align(ylim, True))
        plt.grid(linestyle = '--')
        for node in range(len(data)-1):
                for idx in range(len(data[node])):
                        if idx == (len(data[node])-1):
                                plt.plot(timestamp, data[node][idx], 'k-', linewidth=1)
                                plt.fill_between(timestamp, data[node-1][idx], data[node][idx], alpha=0.2, label=hostname[stage][node])
        plt.legend()
        plt.savefig("{}/{}.jpg".format(stage, title))
        plt.close()

def __draw_cluster_cpuinfo(timestamp, data_before, data_after, label, hostname):
        before = format_data(data_before, label)
        after = format_data(data_after, label)
        low = min(np.min(before), np.min(after))
        high = max(np.max(before), np.max(after))
        __draw_info(timestamp, before, (low, high), 'before', 'CPU_{}'.format(cputime_toname[label]), 'cpu utils (%)', True, hostname)
        __draw_info(timestamp, after, (low, high), 'after', 'CPU_{}'.format(cputime_toname[label]), 'cpu utils (%)', True, hostname)

def __draw_cluster_cpuloadavg(timestamp, data_before, data_after, label, hostname):
        before = format_data(data_before, label)
        after = format_data(data_after, label)
        low = min(np.min(before), np.min(after))
        high = max(np.max(before), np.max(after))
        __draw_info(timestamp, before, (low, high), 'before', 'CPU_{}'.format(cpuloadavg_toname[label]), 'cpu load', False, hostname)
        __draw_info(timestamp, after, (low, high), 'after', 'CPU_{}'.format(cpuloadavg_toname[label]), 'cpu load', False, hostname)

def draw_cluster_cpuinfo(timestamp, data_before, data_after, hostname):
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'utime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'stime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'ntime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'itime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'wtime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'Itime', hostname)
        __draw_cluster_cpuinfo(timestamp, data_before, data_after, 'Stime', hostname)
        __draw_cluster_cpuloadavg(timestamp, data_before, data_after, 'lavg1', hostname)
        __draw_cluster_cpuloadavg(timestamp, data_before, data_after, 'lavg5', hostname)
        __draw_cluster_cpuloadavg(timestamp, data_before, data_after, 'lavg15', hostname)

def __draw_cluster_meminfo(timestamp, data_before, data_after, label, hostname):
        before = format_data(data_before, label)
        after = format_data(data_after, label)
        low = min(np.min(before), np.min(after))
        high = max(np.max(before), np.max(after))
        __draw_info(timestamp, before, (low, high), 'before', 'MEM_{}'.format(mem_toname[label]), 'memory utils (MB)', False, hostname)
        __draw_info(timestamp, after, (low, high), 'after', 'MEM_{}'.format(mem_toname[label]), 'memory utils (MB)', False, hostname)        

def draw_cluster_meminfo(timestamp, data_before, data_after, hostname):
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'physmem', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'freemem', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'cachemem', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'buffermem', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'slabmem', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'cachedrt', hostname)
        __draw_cluster_meminfo(timestamp, data_before, data_after, 'slabreclaim', hostname)

def __draw_cluster_dskinfo(timestamp, data_before, data_after, label, hostname):
        before = format_diskinfo(data_before, label)
        after = format_diskinfo(data_after, label)
        low = min(np.min(before), np.min(after))
        high = max(np.max(before), np.max(after))
        __draw_disk(timestamp, before, (low, high), 'before', 'DSK_{}'.format(disk_toname[label]), disk_toylabel[label], hostname)
        __draw_disk(timestamp, after, (low, high), 'after', 'DSK_{}'.format(disk_toname[label]), disk_toylabel[label], hostname)

def draw_cluster_dskinfo(timestamp, data_before, data_after, hostname):
        __draw_cluster_dskinfo(timestamp, data_before, data_after, 'nread', hostname)
        __draw_cluster_dskinfo(timestamp, data_before, data_after, 'nwrite', hostname)
        __draw_cluster_dskinfo(timestamp, data_before, data_after, 'ndiscrd', hostname)
        __draw_cluster_dskinfo(timestamp, data_before, data_after, 'nrsect', hostname)
        __draw_cluster_dskinfo(timestamp, data_before, data_after, 'nwsect', hostname)

def __draw_cluster_netinfo(timestamp, data_before, data_after, label, hostname):
        before = format_data(data_before, label)
        after = format_data(data_after, label)
        low = min(np.min(before), np.min(after))
        high = max(np.max(before), np.max(after))
        __draw_info(timestamp, before, (low, high), 'before', 'NET_{}'.format(net_toname[label]), net_toname[label], False, hostname)
        __draw_info(timestamp, after, (low, high), 'after', 'NET_{}'.format(net_toname[label]), net_toname[label], False, hostname) 

def draw_cluster_netinfo(timestamp, data_before, data_after, hostname):
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'rpacketsTCP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'spacketsTCP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'activeOpensTCP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'passiveOpensTCP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'retransSegsTCP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'spacketsUDP', hostname)
        __draw_cluster_netinfo(timestamp, data_before, data_after, 'rpacketsUDP', hostname)
