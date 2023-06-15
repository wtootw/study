#!/bin/python3

#import matplotlib.pyplot as plt
#from matplotlib import ticker
import os
import numpy as np
from parse_PRG import get_ProcName
from tools import align

def get_total_cputime(dataset):
        interval = dataset[1]['timestamp']-dataset[0]['timestamp']
        nrcpu = dataset[0]['CPU']['nrcpu']
        return nrcpu*interval

def sub_offset(data):
        base = data[0]
        for i in range(0, len(data)):
                data[i] = data[i] - base
        return data

def calc_diff(data, interval=10):
        diff = [0 for _ in range(len(data))]
        for i in range(1, len(diff)):
                diff[i] = (data[i] - data[i-1])/interval
        return diff

def calc_acc(data):
        acc = [0 for _ in range(len(data))]
        tmp = data[0]
        for i in range(1, len(acc)):
                acc[i] = acc[i-1]+tmp
                tmp += data[i]
        return acc

def parse_PRC(dataset, pids):
        interval = dataset[1]['timestamp']-dataset[0]['timestamp']
        clk_tck = dataset[0]['clktick']
        prc = dict()
        nrpid = len(pids)
        total_cputime = get_total_cputime(dataset)
        stime, utime, rundelay, runtime, pcount, blkdelay, sleepavg, voluntary_ctxt_switches, nonvoluntary_ctxt_switches = [], [], [], [], [], [], [], [], []
        perstime, perutime, perrundelay, perruntime, periotime, perpcount, perblkdelay, persleepavg, pervoluntary_ctxt_switches, pernonvoluntary_ctxt_switches = [[] for _ in range(nrpid)], \
                [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], \
                [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], \
                [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)]

        for pid in pids:
                for record in dataset:
                        nvcsw, nivcsw = 0, 0
                        for proc in record['PRC']:
                                if proc['pid'] == pid:
                                        stime.append(proc['stime']/clk_tck) #convert to second
                                        utime.append(proc['utime']/clk_tck) #convert to second
                                        rundelay.append(proc['rundelay']/1000) #convert to second
                                        runtime.append(proc['runtime']/1000) #convert to second
                                        pcount.append(proc['pcount'])
                                        blkdelay.append(proc['blkdelay']/1000) #convert to second
                                        sleepavg.append(proc['sleepavg'])
                                        nvcsw = proc['voluntary_ctxt_switches']
                                        nivcsw = proc['nonvoluntary_ctxt_switches']
                                elif proc['tgid'] == pid and proc['isproc'] == 0:
                                        nvcsw += proc['voluntary_ctxt_switches']
                                        nivcsw += proc['nonvoluntary_ctxt_switches']
                        voluntary_ctxt_switches.append(nvcsw)
                        nonvoluntary_ctxt_switches.append(nivcsw)                        
        
        stime = np.array(stime)/total_cputime
        utime = np.array(utime)/total_cputime
        iotime = np.array(blkdelay)/total_cputime

        for i in range(0, nrpid):
                perstime[i] = stime[i * len(stime) // nrpid : (i + 1) * len(stime) // nrpid]
                perutime[i] = utime[i * len(utime) // nrpid : (i + 1) * len(utime) // nrpid]
                periotime[i] = iotime[i * len(iotime) // nrpid : (i + 1) * len(iotime) // nrpid]
                perrundelay[i] = rundelay[i * len(rundelay) // nrpid : (i + 1) * len(rundelay) // nrpid]
                perruntime[i] = runtime[i * len(runtime) // nrpid : (i + 1) * len(runtime) // nrpid]
                perpcount[i] = pcount[i * len(pcount) // nrpid : (i + 1) * len(pcount) // nrpid]
                perblkdelay[i] = blkdelay[i * len(blkdelay) // nrpid : (i + 1) * len(blkdelay) // nrpid]
                persleepavg[i] = sleepavg[i * len(sleepavg) // nrpid : (i + 1) * len(sleepavg) // nrpid]
                pervoluntary_ctxt_switches[i] = voluntary_ctxt_switches[i * len(voluntary_ctxt_switches) // nrpid : (i + 1) * len(voluntary_ctxt_switches) // nrpid]
                pernonvoluntary_ctxt_switches[i] = nonvoluntary_ctxt_switches[i * len(nonvoluntary_ctxt_switches) // nrpid : (i + 1) * len(nonvoluntary_ctxt_switches) // nrpid]
        for i in range(0, nrpid):
                pervoluntary_ctxt_switches[i] = calc_diff(pervoluntary_ctxt_switches[i])
                pernonvoluntary_ctxt_switches[i] = calc_diff(pernonvoluntary_ctxt_switches[i])
                perruntime[i] = sub_offset(perruntime[i])
                perblkdelay[i] = sub_offset(perblkdelay[i])
                perpcount[i] = np.divide(perpcount[i], interval)
                perrundelay[i] = calc_acc(perrundelay[i])

        prc['stime'] = perstime #convert to percentage
        prc['utime'] = perutime #convert to percentage
        prc['iotime'] = periotime
        prc['rundelay'] = perrundelay
        prc['runtime'] = perruntime
        prc['pcount'] = perpcount
        prc['blkdelay'] = perblkdelay
        prc['sleepavg'] = persleepavg
        prc['voluntary_ctxt_switches'] = pervoluntary_ctxt_switches
        prc['nonvoluntary_ctxt_switches'] = pernonvoluntary_ctxt_switches
        
        return prc

def draw_utils(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] CPU Utils\nusertime Min: {:.1f}% Max: {:.1f}% Avg:{:.1f}%\nsystime Min: {:.1f}% Max: {:.1f}% Avg:{:.1f}%\n'\
                  'iowait Min: {:.1f}% Max: {:.1f}% Avg: {:.1f}%' \
                  .format(pids[i], get_ProcName(pids[i], stage)[0], 100*np.min(data['utime'][i]), 100*np.max(data['utime'][i]), 100*np.mean(data['utime'][i]),\
                          100*np.min(data['stime'][i]), 100*np.max(data['stime'][i]), 100*np.mean(data['stime'][i]),\
                          100*np.min(data['iotime'][i]), 100*np.max(data['iotime'][i]), 100*np.mean(data['iotime'][i])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Utils (%)')
        plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=1, decimals=1))
        plt.ylim(align(ylim, True))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['utime'][i], 'k-', linewidth=1)
        plt.plot(timestamp, data['stime'][i], 'b-', linewidth=1)
        plt.plot(timestamp, data['iotime'][i], 'g-', linewidth=1)
        plt.legend(['usertime', 'systime', 'iowait'])
        plt.savefig('{}/{}-CPU_Utils.jpg'.format(stage, pids[i]))
        plt.close()

def draw_rundelay(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] SchedStat\nrundelay: {:d}'\
                  .format(pids[i], get_ProcName(pids[i], stage)[0], int(data['rundelay'][i][-1])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Duration (s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['rundelay'][i], 'k-', linewidth=1)
        plt.legend(['rundelay'])
        plt.savefig('{}/{}-SchedStat-rundelay.jpg'.format(stage, pids[i]))
        plt.close()

def draw_runtime(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] SchedStat\nruntime:{:d}'\
                  .format(pids[i], get_ProcName(pids[i], stage)[0], int(data['runtime'][i][-1])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Duration (s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['runtime'][i], 'k-', linewidth=1)
        plt.legend(['runtime'])
        plt.savefig('{}/{}-SchedStat-runtime.jpg'.format(stage, pids[i]))
        plt.close()

def draw_pcount(timestamp, data, pids, ylim, i, stage):
        interval = timestamp[1] - timestamp[0]
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] runcount\nMin: {:.1f} Max: {:.1f} Avg: {:.1f} Total: {:d}'\
                        .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data['pcount'][i]), np.max(data['pcount'][i]), np.mean(data['pcount'][i]), int(np.sum(data['pcount'][i])*interval)))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Freq (Hz)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['pcount'][i], 'k-', linewidth=1)
        plt.legend(['runcount'])
        plt.savefig('{}/{}-pcount.jpg'.format(stage, pids[i]))
        plt.close()

def draw_voluntary_ctxt_switches(timestamp, data, pids, ylim, i, stage):
        interval = timestamp[1] - timestamp[0]
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] voluntary_ctxt_switches\ntotal: {:d}'.format(pids[i], get_ProcName(pids[i], stage)[0], int(np.sum(data['voluntary_ctxt_switches'][i])*interval)))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Freq (Hz)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['voluntary_ctxt_switches'][i], 'k-', linewidth=1)
        plt.savefig('{}/{}-voluntary_ctxt_switches.jpg'.format(stage, pids[i]))  
        plt.close()     

def draw_nonvoluntary_ctxt_switches(timestamp, data, pids, ylim, i, stage):
        interval = timestamp[1] - timestamp[0]
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] nonvoluntary_ctxt_switches\ntotal: {:d}'.format(pids[i], get_ProcName(pids[i], stage)[0], int(np.sum(data['nonvoluntary_ctxt_switches'][i])*interval)))                
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('Freq (Hz)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['nonvoluntary_ctxt_switches'][i], 'k-', linewidth=1)
        plt.savefig('{}/{}-nonvoluntary_ctxt_switches.jpg'.format(stage, pids[i]))   
        plt.close()

def draw_PRC(timestamp, data_before, pids_before, data_after, pids_after):
        if len(pids_before) != len(pids_after):
                exit(-1)
        nr_proc = len(pids_before)
        for i in range(0, nr_proc):
                low = min(np.min(data_before['utime'][i]), np.min(data_before['stime'][i]), np.min(data_after['utime'][i]), np.min(data_after['stime'][i]))
                high = max(np.max(data_before['utime'][i]), np.max(data_before['stime'][i]), np.max(data_after['utime'][i]), np.max(data_after['stime'][i]))
                draw_utils(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_utils(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['rundelay'][i]), np.min(data_after['rundelay'][i]))
                high = max(np.max(data_before['rundelay'][i]), np.max(data_after['rundelay'][i]))
                draw_rundelay(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_rundelay(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['runtime'][i]), np.min(data_after['runtime'][i]))
                high = max(np.max(data_before['runtime'][i]), np.max(data_after['runtime'][i]))
                draw_runtime(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_runtime(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['pcount'][i]), np.min(data_after['pcount'][i]))
                high = max(np.max(data_before['pcount'][i]), np.max(data_after['pcount'][i]))
                draw_pcount(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_pcount(timestamp, data_after, pids_after, (low, high), i, 'after')

                low = min(np.min(data_before['voluntary_ctxt_switches'][i]), np.min(data_after['voluntary_ctxt_switches'][i]))
                high = max(np.max(data_before['voluntary_ctxt_switches'][i]), np.max(data_after['voluntary_ctxt_switches'][i]))
                draw_voluntary_ctxt_switches(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_voluntary_ctxt_switches(timestamp, data_after, pids_after, (low, high), i, 'after')   

                low = min(np.min(data_before['nonvoluntary_ctxt_switches'][i]), np.min(data_after['nonvoluntary_ctxt_switches'][i]))
                high = max(np.max(data_before['nonvoluntary_ctxt_switches'][i]), np.max(data_after['nonvoluntary_ctxt_switches'][i]))
                draw_nonvoluntary_ctxt_switches(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_nonvoluntary_ctxt_switches(timestamp, data_after, pids_after, (low, high), i, 'after')
