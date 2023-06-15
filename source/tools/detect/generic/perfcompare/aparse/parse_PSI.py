#!/bin/python3

#import matplotlib.pyplot as plt
#from matplotlib import ticker
import numpy as np
from tools import align

def parse_PSI(dataset):
    psi = {}
    cpusome_avg10, cpusome_avg60, cpusome_avg300, cpusome_total = [], [], [], []
    memsome_avg10, memsome_avg60, memsome_avg300, memsome_total = [], [], [], []
    memfull_avg10, memfull_avg60, memfull_avg300, memfull_total = [], [], [], []
    iosome_avg10, iosome_avg60, iosome_avg300, iosome_total = [], [], [], []
    iofull_avg10, iofull_avg60, iofull_avg300, iofull_total = [], [], [], []
    
    if 'PSI' not in dataset[0]:
        return None

    for record in dataset:
        cpusome_avg10.append(record['PSI']['cs10'])
        cpusome_avg60.append(record['PSI']['cs60'])
        cpusome_avg300.append(record['PSI']['cs300'])
        cpusome_total.append(record['PSI']['cstot'])

        memsome_avg10.append(record['PSI']['ms10'])
        memsome_avg60.append(record['PSI']['ms60'])
        memsome_avg300.append(record['PSI']['ms300'])
        memsome_total.append(record['PSI']['mstot'])

        memfull_avg10.append(record['PSI']['mf10'])
        memfull_avg60.append(record['PSI']['mf60'])
        memfull_avg300.append(record['PSI']['mf300'])
        memfull_total.append(record['PSI']['mftot'])

        iosome_avg10.append(record['PSI']['ios10'])
        iosome_avg60.append(record['PSI']['ios60'])
        iosome_avg300.append(record['PSI']['ios300'])
        iosome_total.append(record['PSI']['iostot'])

        iofull_avg10.append(record['PSI']['iof10'])
        iofull_avg60.append(record['PSI']['iof60'])
        iofull_avg300.append(record['PSI']['iof300'])
        iofull_total.append(record['PSI']['ioftot'])
    
    psi['cpusome_avg10'] = cpusome_avg10
    psi['cpusome_avg60'] = cpusome_avg60
    psi['cpusome_avg300'] = cpusome_avg300
    psi['cpusome_total'] = cpusome_total

    psi['memsome_avg10'] = memsome_avg10
    psi['memsome_avg60'] = memsome_avg60
    psi['memsome_avg300'] = memsome_avg300
    psi['memsome_total'] = memsome_total

    psi['memfull_avg10'] = memfull_avg10
    psi['memfull_avg60'] = memfull_avg60
    psi['memfull_avg300'] = memfull_avg300
    psi['memfull_total'] = memfull_total

    psi['iosome_avg10'] = iosome_avg10
    psi['iosome_avg60'] = iosome_avg60
    psi['iosome_avg300'] = iosome_avg300
    psi['iosome_total'] = iosome_total

    psi['iofull_avg10'] = iofull_avg10
    psi['iofull_avg60'] = iofull_avg60
    psi['iofull_avg300'] = iofull_avg300
    psi['iofull_total'] = iofull_total

    return psi

def draw_psi_cpusome(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('PSI-cpusome\ncpusome_avg10 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  cpusome_avg60 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  cpusome_avg300 Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['cpusome_avg10']), np.max(data['cpusome_avg10']), np.mean(data['cpusome_avg10']),\
                np.min(data['cpusome_avg60']), np.max(data['cpusome_avg60']),np.mean(data['cpusome_avg60']),\
                np.min(data['cpusome_avg300']), np.max(data['cpusome_avg300']), np.mean(data['cpusome_avg300'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('cpusome Stats')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['cpusome_avg10'], 'k-', linewidth=1)
    plt.plot(timestamp, data['cpusome_avg60'], 'k--', linewidth=1)
    plt.plot(timestamp, data['cpusome_avg300'], 'g-', linewidth=1)
    plt.legend(['cpusome_avg10', 'cpusome_avg60', 'cpusome_avg300'])
    plt.savefig('{}/PSI_cpusome.jpg'.format(stage))
    plt.close()

def draw_psi_cputotal(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.cla()
    plt.title('PSI-cputotal\n\
               cpusome_total Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['cpusome_total']), np.max(data['cpusome_total']), np.mean(data['cpusome_total'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('cpu-total (ms)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['cpusome_total'], 'g--', linewidth=1)
    plt.legend(['cpusome_total'])
    plt.savefig('{}/PSI_cputotal.jpg'.format(stage))
    plt.close()

def draw_psi_memsome(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('PSI-memsome\nmemsome_avg10 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  memsome_avg60 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  memsome_avg300 Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['memsome_avg10']), np.max(data['memsome_avg10']), np.mean(data['memsome_avg10']),\
                np.min(data['memsome_avg60']), np.max(data['memsome_avg60']),np.mean(data['memsome_avg60']),\
                np.min(data['memsome_avg300']), np.max(data['memsome_avg300']), np.mean(data['memsome_avg300'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('memsome Stats')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['memsome_avg10'], 'k-', linewidth=1)
    plt.plot(timestamp, data['memsome_avg60'], 'k--', linewidth=1)
    plt.plot(timestamp, data['memsome_avg300'], 'g-', linewidth=1)
    plt.legend(['memsome_avg10', 'memsome_avg60', 'memsome_avg300'])
    plt.savefig('{}/PSI_memsome.jpg'.format(stage))
    plt.close()

def draw_psi_memfull(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('PSI-memfull\nmemfull_avg10 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  memfull_avg60 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  memfull_avg300 Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['memfull_avg10']), np.max(data['memfull_avg10']), np.mean(data['memfull_avg10']),\
                np.min(data['memfull_avg60']), np.max(data['memfull_avg60']),np.mean(data['memfull_avg60']),\
                np.min(data['memfull_avg300']), np.max(data['memfull_avg300']), np.mean(data['memfull_avg300'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('memfull Stats')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['memfull_avg10'], 'k-', linewidth=1)
    plt.plot(timestamp, data['memfull_avg60'], 'k--', linewidth=1)
    plt.plot(timestamp, data['memfull_avg300'], 'g-', linewidth=1)
    plt.legend(['memfull_avg10', 'memfull_avg60', 'memfull_avg300'])
    plt.savefig('{}/PSI_memfull.jpg'.format(stage))
    plt.close()

def draw_psi_memtotal(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('PSI-memtotal\n\
               memsome_total Min: {:.1f} Max: {:.1f} Avg: {:.1f}\n\
               memfull_total Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['memsome_total']), np.max(data['memsome_total']), np.mean(data['memsome_total']),
                np.min(data['memfull_total']), np.max(data['memfull_total']), np.mean(data['memfull_total'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('memtotal Stats (ms)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['memsome_total'], 'k-', linewidth=1)
    plt.plot(timestamp, data['memfull_total'], 'g--', linewidth=1)
    plt.legend(['memsome_total', 'memfull_total'])
    plt.savefig('{}/PSI_memtotal.jpg'.format(stage))
    plt.close()

def draw_psi_iosome(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.cla()
    plt.title('PSI-iosome\niosome_avg10 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  iosome_avg60 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  iosome_avg300 Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['iosome_avg10']), np.max(data['iosome_avg10']), np.mean(data['iosome_avg10']),\
                np.min(data['iosome_avg60']), np.max(data['iosome_avg60']),np.mean(data['iosome_avg60']),\
                np.min(data['iosome_avg300']), np.max(data['iosome_avg300']), np.mean(data['iosome_avg300'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('iosome Stats')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['iosome_avg10'], 'k-', linewidth=1)
    plt.plot(timestamp, data['iosome_avg60'], 'k--', linewidth=1)
    plt.plot(timestamp, data['iosome_avg300'], 'g-', linewidth=1)
    plt.legend(['iosome_avg10', 'iosome_avg60', 'iosome_avg300'])
    plt.savefig('{}/PSI_iosome.jpg'.format(stage))
    plt.close()

def draw_psi_iofull(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.cla()
    plt.title('PSI-iofull\niofull_avg10 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  iofull_avg60 Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  iofull_avg300 Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['iofull_avg10']), np.max(data['iofull_avg10']), np.mean(data['iofull_avg10']),\
                np.min(data['iofull_avg60']), np.max(data['iofull_avg60']),np.mean(data['iofull_avg60']),\
                np.min(data['iofull_avg300']), np.max(data['iofull_avg300']), np.mean(data['iofull_avg300'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('iofull Stats')
    plt.gca().yaxis.set_major_formatter(ticker.PercentFormatter(xmax=100, decimals=1))
    plt.ylim(align(ylim, True))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['iofull_avg10'], 'k-', linewidth=1)
    plt.plot(timestamp, data['iofull_avg60'], 'k--', linewidth=1)
    plt.plot(timestamp, data['iofull_avg300'], 'g-', linewidth=1)
    plt.legend(['iofull_avg10', 'iofull_avg60', 'iofull_avg300'])
    plt.savefig('{}/PSI_iofull.jpg'.format(stage))
    plt.close()

def draw_psi_iototal(timestamp, data, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.cla()
    plt.title('PSI-iototal\n\
               iosome_total Min: {:.1f} Max: {:.1f} Avg: {:.1f}\n\
               iofull_total Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(
                np.min(data['iosome_total']), np.max(data['iosome_total']), np.mean(data['iosome_total']),
                np.min(data['iofull_total']), np.max(data['iofull_total']), np.mean(data['iofull_total'])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')    
    plt.ylabel('iototal Stats (ms)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['iosome_total'], 'k-', linewidth=1)
    plt.plot(timestamp, data['iofull_total'], 'g--', linewidth=1)
    plt.legend(['iosome_total', 'iofull_total'])
    plt.savefig('{}/PSI_iototal.jpg'.format(stage))
    plt.close()

def draw_psi(timestamp, data_before, data_after):
    if data_before is None or data_after is None:
        return None

    low = min(np.min(data_before['cpusome_avg10']), np.min(data_before['cpusome_avg60']), \
              np.min(data_before['cpusome_avg300']), np.min(data_after['cpusome_avg10']), \
              np.min(data_after['cpusome_avg60']), np.min(data_after['cpusome_avg300']))
    high = max(np.max(data_before['cpusome_avg10']), np.max(data_before['cpusome_avg60']), \
              np.max(data_before['cpusome_avg300']), np.max(data_after['cpusome_avg10']), \
              np.max(data_after['cpusome_avg60']), np.max(data_after['cpusome_avg300']))
    draw_psi_cpusome(timestamp, data_before, (low, high), 'before')
    draw_psi_cpusome(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['cpusome_total']), np.min(data_after['cpusome_total']))
    high = max(np.max(data_before['cpusome_total']), np.max(data_after['cpusome_total']))
    draw_psi_cputotal(timestamp, data_before, (low, high), 'before')
    draw_psi_cputotal(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['memsome_avg10']), np.min(data_before['memsome_avg60']), \
              np.min(data_before['memsome_avg300']), np.min(data_after['memsome_avg10']), \
              np.min(data_after['memsome_avg60']), np.min(data_after['memsome_avg300']))
    high = max(np.max(data_before['memsome_avg10']), np.max(data_before['memsome_avg60']), \
              np.max(data_before['memsome_avg300']), np.max(data_after['memsome_avg10']), \
              np.max(data_after['memsome_avg60']), np.max(data_after['memsome_avg300']))  
    draw_psi_memsome(timestamp, data_before, (low, high), 'before')
    draw_psi_memsome(timestamp, data_after, (low, high), 'after')
    
    low = min(np.min(data_before['memfull_avg10']), np.min(data_before['memfull_avg60']), \
              np.min(data_before['memfull_avg300']), np.min(data_after['memfull_avg10']), \
              np.min(data_after['memfull_avg60']), np.min(data_after['memfull_avg300']))
    high = max(np.max(data_before['memfull_avg10']), np.max(data_before['memfull_avg60']), \
              np.max(data_before['memfull_avg300']), np.max(data_after['memfull_avg10']), \
              np.max(data_after['memfull_avg60']), np.max(data_after['memfull_avg300']))  
    draw_psi_memfull(timestamp, data_before, (low, high), 'before')
    draw_psi_memfull(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['memsome_total']), np.min(data_before['memfull_total']), \
              np.min(data_after['memsome_total']), np.min(data_after['memfull_total']))
    high = max(np.max(data_before['memsome_total']), np.max(data_before['memfull_total']), \
              np.max(data_after['memsome_total']), np.max(data_after['memfull_total']))
    draw_psi_memtotal(timestamp, data_before, (low, high), 'before')
    draw_psi_memtotal(timestamp, data_after, (low, high), 'after')

    low = min(np.min(data_before['iosome_avg10']), np.min(data_before['iosome_avg60']), \
              np.min(data_before['iosome_avg300']), np.min(data_after['iosome_avg10']), \
              np.min(data_after['iosome_avg60']), np.min(data_after['iosome_avg300']))
    high = max(np.max(data_before['iosome_avg10']), np.max(data_before['iosome_avg60']), \
              np.max(data_before['iosome_avg300']), np.max(data_after['iosome_avg10']), \
              np.max(data_after['iosome_avg60']), np.max(data_after['iosome_avg300']))  
    draw_psi_iosome(timestamp, data_before, (low, high), 'before')
    draw_psi_iosome(timestamp, data_after, (low, high), 'after')    

    low = min(np.min(data_before['iofull_avg10']), np.min(data_before['iofull_avg60']), \
              np.min(data_before['iofull_avg300']), np.min(data_after['iofull_avg10']), \
              np.min(data_after['iofull_avg60']), np.min(data_after['iofull_avg300']))
    high = max(np.max(data_before['iofull_avg10']), np.max(data_before['iofull_avg60']), \
              np.max(data_before['iofull_avg300']), np.max(data_after['iofull_avg10']), \
              np.max(data_after['iofull_avg60']), np.max(data_after['iofull_avg300']))  
    draw_psi_iofull(timestamp, data_before, (low, high), 'before')
    draw_psi_iofull(timestamp, data_after, (low, high), 'after')   


    low = min(np.min(data_before['iosome_total']), np.min(data_before['iofull_total']), \
              np.min(data_after['iosome_total']), np.min(data_after['iofull_total']))
    high = max(np.max(data_before['iosome_total']), np.max(data_before['iofull_total']), \
              np.max(data_after['iosome_total']), np.max(data_after['iofull_total']))
    draw_psi_iototal(timestamp, data_before, (low, high), 'before')
    draw_psi_iototal(timestamp, data_after, (low, high), 'after')
