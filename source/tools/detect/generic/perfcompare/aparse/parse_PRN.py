#!/bin/python3

#import matplotlib.pyplot as plt
from parse_PRG import get_ProcName
import numpy as np
from tools import align

def parse_PRN(dataset, timestamp, pids):
        nrpid = len(pids)
        interval = timestamp[1] - timestamp[0]
        prn, tcpsnd, tcpssz, tcprcv, tcprsz, udpsnd, udpssz, udprcv, udprsz = dict(), [], [], [], [], [], [], [], []
        pertcpsnd, pertcpssz, pertcprcv, pertcprsz, perudpsnd, perudpssz, perudprcv, perudprsz = [[] for _ in range(nrpid)], \
                [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], \
                [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)]
        
        if 'PRN' not in dataset[0]:
                print('Warning: please make sure the netatop kernel module is loaded and the netatopd daemon is active!')
                return None

        for pid in pids:
                for record in dataset:
                        for proc in record['PRN']:
                                if proc['pid'] == pid:
                                        tcpsnd.append(int(proc['tcpsnd'])/interval)  #convert to packet/s                           
                                        tcprcv.append(int(proc['tcprcv'])/interval)
                                        udpsnd.append(int(proc['udpsnd'])/interval)  
                                        udprcv.append(int(proc['udprcv'])/interval)
                                        tcpssz.append(int(proc['tcpssz'])/(interval*1000000)) #convert to MB/s
                                        udpssz.append(int(proc['udpssz'])/(interval*1000000))
                                        tcprsz.append(int(proc['tcprsz'])/(interval*1000000))
                                        udprsz.append(int(proc['udprsz'])/(interval*1000000))
                                        break
        for i in range(0, nrpid):
                pertcpsnd[i] = tcpsnd[i * len(tcpsnd) // nrpid : (i + 1) * len(tcpsnd) // nrpid]
                pertcpssz[i] = tcpssz[i * len(tcpssz) // nrpid : (i + 1) * len(tcpssz) // nrpid]
                pertcprcv[i] = tcprcv[i * len(tcprcv) // nrpid : (i + 1) * len(tcprcv) // nrpid]
                pertcprsz[i] = tcprsz[i * len(tcprsz) // nrpid : (i + 1) * len(tcprsz) // nrpid]
                perudpsnd[i] = udpsnd[i * len(udpsnd) // nrpid : (i + 1) * len(udpsnd) // nrpid]
                perudpssz[i] = udpssz[i * len(udpssz) // nrpid : (i + 1) * len(udpssz) // nrpid]
                perudprcv[i] = udprcv[i * len(udprcv) // nrpid : (i + 1) * len(udprcv) // nrpid]
                perudprsz[i] = udprsz[i * len(udprsz) // nrpid : (i + 1) * len(udprsz) // nrpid]
        
        prn['tcpsnd'] = pertcpsnd
        prn['tcprcv'] = pertcprcv
        prn['udpsnd'] = perudpsnd
        prn['udprcv'] = perudprcv
        prn['tcpssz'] = pertcpssz
        prn['udpssz'] = perudpssz
        prn['tcprsz'] = pertcprsz
        prn['udprsz'] = perudprsz

        return prn

def draw_NetInfo1(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}]-NET PPS\ntcpsnd Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  tcprcv Min: {:.1f} Max: {:.1f} Avg: {:.1f}\n\
                        udpsnd Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  udprcv Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                        .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data['tcpsnd'][i]), np.max(data['tcpsnd'][i]), np.mean(data['tcpsnd'][i]),\
                        np.min(data['tcprcv'][i]), np.max(data['tcprcv'][i]), np.mean(data['tcprcv'][i]),\
                        np.min(data['udpsnd'][i]), np.max(data['udpsnd'][i]), np.mean(data['udpsnd'][i]),\
                        np.min(data['udprcv'][i]), np.max(data['udprcv'][i]), np.mean(data['udprcv'][i])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('PPS')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['tcpsnd'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['tcprcv'][i], 'r--', linewidth=1)
        plt.plot(timestamp, data['udpsnd'][i], 'g:', linewidth=1)
        plt.plot(timestamp, data['udprcv'][i], 'b-.', linewidth=1)
        plt.legend(['tcpsnd', 'tcprcv', 'udpsnd', 'udprcv'])
        plt.savefig('{}/{}-NetInfo1.jpg'.format(stage, pids[i]))
        plt.close()

def draw_NetInfo2(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}]-NET BandWidth\ntcpssz Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  tcprsz Min: {:.1f} Max: {:.1f} Avg: {:.1f}\n\
                  udpssz Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  udprsz Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                  .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data['tcpssz'][i]), np.max(data['tcpssz'][i]), np.mean(data['tcpssz'][i]),\
                  np.min(data['tcprsz'][i]), np.max(data['tcprsz'][i]), np.mean(data['tcprsz'][i]),\
                  np.min(data['udpssz'][i]), np.max(data['udpssz'][i]), np.mean(data['udpssz'][i]),\
                  np.min(data['udprsz'][i]), np.max(data['udprsz'][i]), np.mean(data['udprsz'][i])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('BandWidth (MB/s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['tcpssz'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['tcprsz'][i], 'r--', linewidth=1)
        plt.plot(timestamp, data['udpssz'][i], 'g:', linewidth=1)
        plt.plot(timestamp, data['udprsz'][i], 'b-.', linewidth=1)
        plt.legend(['tcpssz', 'tcprsz', 'udpssz', 'udprsz'])
        plt.savefig('{}/{}-NetInfo2.jpg'.format(stage, pids[i]))

def draw_PRN(timestamp, data_before, pids_before, data_after, pids_after):
        if data_before is None or data_after is None:
                return
        if len(pids_before) != len(pids_after):
                exit(-1)
        nr_proc = len(pids_before)
        for i in range(0, nr_proc):
                low = min(np.min(data_before['tcpsnd'][i]), np.min(data_before['tcprcv'][i]), \
                          np.min(data_before['udpsnd'][i]), np.min(data_before['udprcv'][i]), \
                          np.min(data_after['tcpsnd'][i]), np.min(data_after['tcprcv'][i]),\
                          np.min(data_after['udpsnd'][i]), np.min(data_after['udprcv'][i]))
                high = max(np.max(data_before['tcpsnd'][i]), np.max(data_before['tcprcv'][i]), \
                          np.max(data_before['udpsnd'][i]), np.max(data_before['udprcv'][i]), \
                          np.max(data_after['tcpsnd'][i]), np.max(data_after['tcprcv'][i]),\
                          np.max(data_after['udpsnd'][i]), np.max(data_after['udprcv'][i]))
                draw_NetInfo1(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_NetInfo1(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['tcpssz'][i]), np.min(data_before['tcprsz'][i]), \
                          np.min(data_before['udpssz'][i]), np.min(data_before['udprsz'][i]), \
                          np.min(data_after['tcpssz'][i]), np.min(data_after['tcprsz'][i]),\
                          np.min(data_after['udpssz'][i]), np.min(data_after['udprsz'][i]))
                high = max(np.max(data_before['tcpssz'][i]), np.max(data_before['tcprsz'][i]), \
                          np.max(data_before['udpssz'][i]), np.max(data_before['udprsz'][i]), \
                          np.max(data_after['tcpssz'][i]), np.max(data_after['tcprsz'][i]),\
                          np.max(data_after['udpssz'][i]), np.max(data_after['udprsz'][i]))
                draw_NetInfo2(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_NetInfo2(timestamp, data_after, pids_after, (low, high), i, 'after')
