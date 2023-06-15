#!/bin/python3

#import matplotlib.pyplot as plt
from parse_PRG import get_ProcName
import numpy as np
from tools import align

def parse_PRD(dataset, pids, timestamp):
        prd = {'rsz':[], 'wsz':[], 'rio':[], 'wio':[], 'rchar':[], 'wchar':[]}
        rsz, wsz, rio, wio, rchar, wchar = [], [], [], [], [], []
        nrpid = len(pids)
        perrsz, perwsz, perrio, perwio, perrchar, perwchar = [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], \
                         [[] for _ in range(nrpid)], [[] for _ in range(nrpid)], [[] for _ in range(nrpid)]
        for pid in pids:
                for record in dataset:
                        for proc in record['PRD']:
                                if proc['pid'] == pid:
                                        rsz.append(proc['rsz'])
                                        wsz.append(proc['wsz'])
                                        rio.append(proc['rio'])
                                        wio.append(proc['wio'])
                                        rchar.append(proc['rchar'])
                                        wchar.append(proc['wchar'])
                                        break

        for i in range(0, nrpid):
                perrsz[i] = rsz[i * len(rsz) // nrpid : (i + 1) * len(rsz) // nrpid]
                perwsz[i] = wsz[i * len(wsz) // nrpid : (i + 1) * len(wsz) // nrpid]     
                perrio[i] = rio[i * len(rio) // nrpid : (i + 1) * len(rio) // nrpid]  
                perwio[i] = wio[i * len(wio) // nrpid : (i + 1) * len(wio) // nrpid]  
                perrchar[i] = rchar[i * len(rchar) // nrpid : (i + 1) * len(rchar) // nrpid]  
                perwchar[i] = wchar[i * len(wchar) // nrpid : (i + 1) * len(wchar) // nrpid]                    

        prd['rsz'] = perrsz
        prd['wsz'] = perwsz
        prd['rio'] = perrio
        prd['wio'] = perwio
        prd['rchar'] = perrchar
        prd['wchar'] = perwchar

        rst = calc_bw(timestamp, prd, pids)

        return rst

def calc_bw(timestamp, data, pids):
        interval = timestamp[1] - timestamp[0]
        
        allresult = dict()

        for i in range(len(pids)):
                io_bw = {'read':[], 'write':[]}
                io_bw_sysc = {'read':[], 'write':[]}
                io_amount_sysc = {'read':0, 'write':0}
                io_amount = {'read': 0, 'write': 0}
                io_transfer = {'read':[], 'write': []}
                
                result = {'bw':{}, 'bw_sysc':{}, 'amount':{}, 'amount_sysc':{}, 'io_transfer':{}}
                
                for record in data['rsz'][i]:
                        r = record*512/1000000
                        io_amount['read'] += r
                        io_bw['read'].append(r/interval)
                for record in data['wsz'][i]:
                        w = record*512/1000000
                        io_amount['write'] += w
                        io_bw['write'].append(w/interval)

                for record in data['rchar'][i]:
                        r = record/1000000
                        io_amount_sysc['read'] += r
                        io_bw_sysc['read'].append(r/interval)
                for record in data['wchar'][i]:
                        w = record/1000000
                        io_amount_sysc['write'] += w
                        io_bw_sysc['write'].append(w/interval)

                for record in data['rio'][i]:
                        io_transfer['read'].append(record/interval)
                for record in data['wio'][i]:
                        io_transfer['write'].append(record/interval)

                result['bw'].update(io_bw)
                result['bw_sysc'].update(io_bw_sysc)
                result['amount'].update(io_amount)
                result['amount_sysc'].update(io_amount_sysc)
                result['io_transfer'].update(io_transfer)


                perresult = {pids[i]: result}
                allresult.update(perresult)
        
        return allresult

def draw_ReadDisk(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] ReadDisk\nBlkRead Min: {:.1f} MB/s Max: {:.1f} MB/s Avg: {:.1f} MB/s Amount: {:.1f} MB\n\
                        SysRead Min: {:.1f} MB/s Max: {:.1f} MB/s Avg: {:.1f} MB/s Amount: {:.1f} MB'\
                .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data[pids[i]]['bw']['read']), np.max(data[pids[i]]['bw']['read']), np.mean(data[pids[i]]['bw']['read']), data[pids[i]]['amount']['read'],
                        np.min(data[pids[i]]['bw_sysc']['read']), np.max(data[pids[i]]['bw_sysc']['read']), np.mean(data[pids[i]]['bw_sysc']['read']), data[pids[i]]['amount_sysc']['read']))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('BandWidth (MB/s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data[pids[i]]['bw']['read'], 'k-', linewidth=1)
        plt.plot(timestamp, data[pids[i]]['bw_sysc']['read'], 'g--', linewidth=1)
        plt.legend(['BlkRead', 'SysRead'])
        plt.savefig('{}/{}-ReadDisk.jpg'.format(stage, pids[i]))
        plt.close()

def draw_WriteDisk(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] WriteDisk\nBlkWrite Min: {:.1f} MB/s Max: {:.1f} MB/s Avg: {:.1f} MB/s Amount: {:.1f} MB\n\
                        SysWrite Min: {:.1f} MB/s Max: {:.1f} MB/s Avg: {:.1f} MB/s Amount: {:.1f} MB'\
                .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data[pids[i]]['bw']['write']), np.max(data[pids[i]]['bw']['write']), np.mean(data[pids[i]]['bw']['write']), data[pids[i]]['amount']['write'],
                        np.min(data[pids[i]]['bw_sysc']['write']), np.max(data[pids[i]]['bw_sysc']['write']), np.mean(data[pids[i]]['bw_sysc']['write']), data[pids[i]]['amount_sysc']['write']))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('BandWidth (MB/s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data[pids[i]]['bw']['write'], 'k-', linewidth=1)
        plt.plot(timestamp, data[pids[i]]['bw_sysc']['write'], 'g--', linewidth=1)
        plt.legend(['BlkWrite', 'SysWrite'])
        plt.savefig('{}/{}-WriteDisk.jpg'.format(stage, pids[i]))
        plt.close()

def draw_IO_Transfer(timestamp, data, pids, ylim, i, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('[{}-{}] IOPS\nSysRead Min: {:.1f} Max: {:.1f} Avg: {:.1f} Amount: {:.1f}\n\
                        SysWrite Min: {:.1f} Max: {:.1f} Avg: {:.1f} Amount: {:.1f}'\
                .format(pids[i], get_ProcName(pids[i], stage)[0], np.min(data[pids[i]]['io_transfer']['read']), np.max(data[pids[i]]['io_transfer']['read']), np.mean(data[pids[i]]['io_transfer']['read']), np.sum(data[pids[i]]['io_transfer']['read']),
                        np.min(data[pids[i]]['io_transfer']['write']), np.max(data[pids[i]]['io_transfer']['write']), np.mean(data[pids[i]]['io_transfer']['write']), np.sum(data[pids[i]]['io_transfer']['write'])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('Time (s)')
        plt.ylabel('IOPS')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data[pids[i]]['io_transfer']['read'], 'k-', linewidth=1)
        plt.plot(timestamp, data[pids[i]]['io_transfer']['write'], 'g--', linewidth=1)
        plt.legend(['SysRead', 'SysWrite'])
        plt.savefig('{}/{}-IO_Transfer.jpg'.format(stage, pids[i]))  
        plt.close()

def draw_PRD(timestamp, data_before, pids_before, data_after, pids_after):
        if len(pids_before) != len(pids_after):
                exit(-1)
        nr_proc = len(pids_before)
        for i in range(0, nr_proc):

                low = min(np.min(data_before[pids_before[i]]['bw']['read']), \
                          np.min(data_before[pids_before[i]]['bw_sysc']['read']), \
                          np.min(data_after[pids_after[i]]['bw']['read']), \
                          np.min(data_after[pids_after[i]]['bw_sysc']['read']))
                high = max(np.max(data_before[pids_before[i]]['bw']['read']), \
                          np.max(data_before[pids_before[i]]['bw_sysc']['read']), \
                          np.max(data_after[pids_after[i]]['bw']['read']), \
                          np.max(data_after[pids_after[i]]['bw_sysc']['read']))     
                draw_ReadDisk(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_ReadDisk(timestamp, data_after, pids_after, (low, high), i, 'after') 

                low = min(np.min(data_before[pids_before[i]]['bw']['write']), \
                          np.min(data_before[pids_before[i]]['bw_sysc']['write']), \
                          np.min(data_after[pids_after[i]]['bw']['write']), \
                          np.min(data_after[pids_after[i]]['bw_sysc']['write']))
                high = max(np.max(data_before[pids_before[i]]['bw']['write']), \
                          np.max(data_before[pids_before[i]]['bw_sysc']['write']), \
                          np.max(data_after[pids_after[i]]['bw']['write']), \
                          np.max(data_after[pids_after[i]]['bw_sysc']['write']))     
                draw_WriteDisk(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_WriteDisk(timestamp, data_after, pids_after, (low, high), i, 'after')                 

                low = min(np.min(data_before[pids_before[i]]['io_transfer']['read']), \
                          np.min(data_before[pids_before[i]]['io_transfer']['write']), \
                          np.min(data_after[pids_after[i]]['io_transfer']['read']), \
                          np.min(data_after[pids_after[i]]['io_transfer']['write']))
                high = max(np.max(data_before[pids_before[i]]['io_transfer']['read']), \
                          np.max(data_before[pids_before[i]]['io_transfer']['write']), \
                          np.max(data_after[pids_after[i]]['io_transfer']['read']), \
                          np.max(data_after[pids_after[i]]['io_transfer']['write']))                 
                draw_IO_Transfer(timestamp, data_before, pids_before, (low, high), i, 'before')
                draw_IO_Transfer(timestamp, data_after, pids_after, (low, high), i, 'after')          
