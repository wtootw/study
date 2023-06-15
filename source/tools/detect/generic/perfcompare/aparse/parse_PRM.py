#!/bin/python3

#import matplotlib.pyplot as plt
#from matplotlib.ticker import MaxNLocator
import numpy as np
from parse_PRG import get_ProcName
from tools import align

def parse_PRM(dataset, pids):
        nrpid = len(pids)
        prm, minflt, majflt, vmem, rmem, pmem, vexec, vdata, vstack, vlibs, vgrow, rgrow, vlock, vswap, vpeak, \
                vpin, vhwm, vrss, rssanon, rssfile, rssshmem, vpte = dict(), [], [], [], [], [], [], [], [], [] \
                , [], [], [], [], [], [], [], [], [], [], [], []
        perminflt, permajflt, pervmem, perrmem, perpmem, pervexec, pervdata, pervstack, pervlibs, pervgrow, perrgrow, \
        pervlock, pervswap, pervpeak, pervpin, pervhwm, pervrss, perrssanon, perrssfile, perrssshmem, pervpte \
                = [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)] \
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)] \
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)] \
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)] \
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)] \
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)]\
                , [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)]
        
        interval = dataset[1]['timestamp'] - dataset[0]['timestamp']
        for pid in pids:
                for record in dataset:
                        for proc in record['PRM']:
                                if proc['pid'] == pid:
                                        minflt.append(proc['minflt']/interval)
                                        majflt.append(proc['majflt']/interval)
                                        vmem.append(proc['vmem']/1000)
                                        rmem.append(proc['rmem']/1000)
                                        pmem.append(proc['pmem']/1000)
                                        vexec.append(proc['vexec']/1000)
                                        vdata.append(proc['vdata']/1000)
                                        vstack.append(proc['vstack']/1000)
                                        vlibs.append(proc['vlibs']/1000)
                                        vgrow.append(proc['vgrow']/1000)
                                        rgrow.append(proc['rgrow']/1000)
                                        vlock.append(proc['vlock']/1000)
                                        vswap.append(proc['vswap']/1000)
                                        vpeak.append(proc['vpeak']/1000)
                                        vpin.append(proc['vpin']/1000)
                                        vhwm.append(proc['vhwm']/1000)
                                        vrss.append(proc['vrss']/1000)
                                        rssanon.append(proc['rssanon']/1000)
                                        rssfile.append(proc['rssfile']/1000)
                                        rssshmem.append(proc['rssshmem']/1000)
                                        vpte.append(proc['vpte']/1000)
        
        for i in range(0, nrpid):
                perminflt[i] = minflt[i * len(minflt) // nrpid : (i + 1) * len(minflt) // nrpid]
                permajflt[i] = majflt[i * len(majflt) // nrpid : (i + 1) * len(majflt) // nrpid]
                pervmem[i] = vmem[i * len(vmem) // nrpid : (i + 1) * len(vmem) // nrpid]
                perrmem[i] = rmem[i * len(rmem) // nrpid : (i + 1) * len(rmem) // nrpid]
                perpmem[i] = pmem[i * len(pmem) // nrpid : (i + 1) * len(pmem) // nrpid]
                pervexec[i] = vexec[i * len(vexec) // nrpid : (i + 1) * len(vexec) // nrpid]
                pervdata[i] = vdata[i * len(vdata) // nrpid : (i + 1) * len(vdata) // nrpid]
                pervstack[i] = vstack[i * len(vstack) // nrpid : (i + 1) * len(vstack) // nrpid]
                pervlibs[i] = vlibs[i * len(vlibs) // nrpid : (i + 1) * len(vlibs) // nrpid]
                pervgrow[i] = vgrow[i * len(vgrow) // nrpid : (i + 1) * len(vgrow) // nrpid]
                perrgrow[i] = rgrow[i * len(rgrow) // nrpid : (i + 1) * len(rgrow) // nrpid]
                pervlock[i] = vlock[i * len(vlock) // nrpid : (i + 1) * len(vlock) // nrpid]
                pervswap[i] = vswap[i * len(vswap) // nrpid : (i + 1) * len(vswap) // nrpid]
                pervpeak[i] = vpeak[i * len(vpeak) // nrpid : (i + 1) * len(vpeak) // nrpid]
                pervpin[i] = vpin[i * len(vpin) // nrpid : (i + 1) * len(vpin) // nrpid]
                pervhwm[i] = vhwm[i * len(vhwm) // nrpid : (i + 1) * len(vhwm) // nrpid]
                pervrss[i] = vrss[i * len(vrss) // nrpid : (i + 1) * len(vrss) // nrpid]
                perrssanon[i] = rssanon[i * len(rssanon) // nrpid : (i + 1) * len(rssanon) // nrpid]
                perrssfile[i] = rssfile[i * len(rssfile) // nrpid : (i + 1) * len(rssfile) // nrpid]
                perrssshmem[i] = rssshmem[i * len(rssshmem) // nrpid : (i + 1) * len(rssshmem) // nrpid]
                pervpte[i] = vpte[i * len(vpte) // nrpid : (i + 1) * len(vpte) // nrpid]

        prm['minflt'] = perminflt
        prm['majflt'] = permajflt
        prm['vmem'] = pervmem
        prm['rmem'] = perrmem
        prm['pmem'] = perpmem
        prm['vexec'] = pervexec
        prm['vdata'] = pervdata
        prm['vstack'] = pervstack
        prm['vlibs'] = pervlibs
        prm['vgrow'] = pervgrow
        prm['rgrow'] = perrgrow
        prm['vlock'] = pervlock
        prm['vswap'] = pervswap
        prm['vpeak'] = pervpeak
        prm['vpin'] = pervpin
        prm['vhwm'] = pervhwm
        prm['vrss'] = pervrss
        prm['rssanon'] = perrssanon
        prm['rssfile'] = perrssfile
        prm['rssshmem'] = perrssshmem
        prm['vpte'] = pervpte

        return prm

def draw_pagefault(timestamp, data, pids, ylim, i, stage):
        interval = timestamp[1] - timestamp[0]
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] PageFault Info\nminflt: {} majflt: {} pagefault: {}'\
                        .format(pids[i], get_ProcName(pids[i], stage)[0], int(np.sum(data['minflt'][i])*interval), int(np.sum(data['majflt'][i])*interval),
                                int(np.sum(data['minflt'][i])*interval+np.sum(data['majflt'][i])*interval)))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Freq (Hz)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['minflt'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['majflt'][i], 'b--', linewidth=1)
        plt.legend(['minflt', 'majflt'])
        plt.savefig('{}/{}-PageFault.jpg'.format(stage, pids[i]))
        plt.close()

def draw_MemInfo1(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.ticklabel_format(style='plain')
        plt.title('[{}-{}] Real Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['vrss'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['rssanon'][i], 'r--', linewidth=1)
        plt.legend(['VmRSS','RssAnon'])
        plt.savefig('{}/{}-MemInfo1.jpg'.format(stage, pids[i]))
        plt.close()

def draw_MemInfo2(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.ticklabel_format(style='plain')
        plt.title('[{}-{}] Real Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['rssfile'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['rssshmem'][i], 'r--', linewidth=1)
        plt.legend(['RssFile', 'RssShmem'])
        plt.savefig('{}/{}-MemInfo2.jpg'.format(stage, pids[i]))
        plt.close()

def draw_MemInfo3(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.ticklabel_format(style='plain')
        plt.title('[{}-{}] Virtual Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['vmem'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['vdata'][i], 'r--', linewidth=1)
        plt.legend(['VmSize', 'VmData'])
        plt.savefig('{}/{}-MemInfo3.jpg'.format(stage, pids[i]))
        plt.close()

def draw_MemInfo4(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.ticklabel_format(style='plain')
        plt.title('[{}-{}] Virtual Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['vexec'][i], 'k-', linewidth=1)        
        plt.plot(timestamp, data['vstack'][i], 'r--', linewidth=1)
        plt.plot(timestamp, data['vlibs'][i], 'g-.', linewidth=1) 
        plt.plot(timestamp, data['vpte'][i], 'b-.', linewidth=1) 
        plt.legend(['VmExe', 'VmStk', 'VmLib', 'VmPTE'])  
        plt.savefig('{}/{}-MemInfo4.jpg'.format(stage, pids[i])) 
        plt.close()

def draw_MemInfo5(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] Virtual Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['vlock'][i], 'r--', linewidth=1)
        plt.plot(timestamp, data['vswap'][i], 'g-.', linewidth=1)
        plt.plot(timestamp, data['vpin'][i], 'b-.', linewidth=1)
        plt.legend(['VmLck', 'VmSwap', 'VmPin'])
        plt.savefig('{}/{}-MemInfo5.jpg'.format(stage, pids[i]))
        plt.close()

def draw_MemInfo6(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] Virtual Memory Info'.format(pids[i], get_ProcName(pids[i], stage)[0]))
        plt.xlabel('Time (s)')
        plt.ylabel('Size (MB)')
        plt.ylim(align(ylim))
        plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
        plt.ticklabel_format(style='plain', useOffset=False)
        plt.grid(linestyle = '--')   
        plt.plot(timestamp, data['vhwm'][i], 'k-', linewidth=1)  
        plt.plot(timestamp, data['vpeak'][i], 'g-.', linewidth=1)
        plt.legend(['VmHWM', 'VmPeak'])
        plt.savefig('{}/{}-MemInfo6.jpg'.format(stage, pids[i]))  
        plt.close()

def draw_PRM(timestamp, data_before, pids_before, data_after, pids_after):
        if len(pids_before) != len(pids_after):
                exit(-1)
        nr_proc = len(pids_before)
        for i in range(0, nr_proc):
                low = min(np.min(data_before['minflt'][i]), np.min(data_before['majflt'][i]), \
                          np.min(data_after['minflt'][i]), np.min(data_after['majflt'][i]))
                high = max(np.max(data_before['minflt'][i]), np.max(data_before['majflt'][i]), \
                           np.max(data_after['minflt'][i]), np.max(data_after['majflt'][i]))
                draw_pagefault(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_pagefault(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['vrss'][i]), np.min(data_before['rssanon'][i]), \
                           np.min(data_after['vrss'][i]), np.min(data_after['rssanon'][i]))
                high = max(np.max(data_before['vrss'][i]), np.max(data_before['rssanon'][i]), \
                           np.max(data_after['vrss'][i]), np.max(data_after['rssanon'][i]))
                draw_MemInfo1(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo1(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['rssfile'][i]), np.min(data_before['rssshmem'][i]), \
                          np.min(data_after['rssfile'][i]), np.min(data_after['rssshmem'][i]))
                high = max(np.max(data_before['rssfile'][i]), np.max(data_before['rssshmem'][i]), \
                          np.max(data_after['rssfile'][i]), np.max(data_after['rssshmem'][i]))
                draw_MemInfo2(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo2(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['vmem'][i]), np.min(data_before['vdata'][i]), \
                          np.min(data_after['vmem'][i]), np.min(data_after['vdata'][i]))
                high = max(np.max(data_before['vmem'][i]), np.max(data_before['vdata'][i]), \
                          np.max(data_after['vmem'][i]), np.max(data_after['vdata'][i]))
                draw_MemInfo3(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo3(timestamp, data_after, pids_after, (low, high), i, 'after')          

                low = min(np.min(data_before['vexec'][i]), np.min(data_before['vstack'][i]), \
                          np.min(data_before['vlibs'][i]), np.min(data_before['vpte'][i]), \
                          np.min(data_after['vexec'][i]), np.min(data_after['vstack'][i]),\
                          np.min(data_after['vlibs'][i]), np.min(data_after['vpte'][i]))
                high = max(np.max(data_before['vexec'][i]), np.max(data_before['vstack'][i]), \
                          np.max(data_before['vlibs'][i]), np.max(data_before['vpte'][i]), \
                          np.max(data_after['vexec'][i]), np.max(data_after['vstack'][i]),\
                          np.max(data_after['vlibs'][i]), np.max(data_after['vpte'][i]))
                draw_MemInfo4(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo4(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['vlock'][i]), np.min(data_before['vswap'][i]), \
                          np.min(data_before['vpin'][i]), np.min(data_after['vlock'][i]),\
                          np.min(data_after['vswap'][i]), np.min(data_after['vpin'][i]))
                high = max(np.max(data_before['vlock'][i]), np.max(data_before['vswap'][i]), \
                           np.max(data_before['vpin'][i]), np.max(data_after['vlock'][i]),\
                           np.max(data_after['vswap'][i]), np.max(data_after['vpin'][i]))
                draw_MemInfo5(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo5(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['vhwm'][i]), np.min(data_before['vpeak'][i]), \
                          np.min(data_after['vhwm'][i]), np.min(data_after['vpeak'][i]))
                high = max(np.max(data_after['vhwm'][i]), np.max(data_before['vpeak'][i]), \
                           np.max(data_after['vhwm'][i]), np.max(data_after['vpeak'][i]))
                draw_MemInfo6(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_MemInfo6(timestamp, data_after, pids_after, (low, high), i, 'after')
