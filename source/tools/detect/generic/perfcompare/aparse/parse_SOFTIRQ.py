#!/bin/python3

#import matplotlib.pyplot as plt
import sys
import numpy as np
from tools import align

def record_check_add(record, key, softirqs, nr_cpu, isprint):
        if key in record:
                softirqs[key].append(record[key])
        else:
                softirqs[key].append([0 for _ in range(nr_cpu)])
                if key not in isprint:
                        isprint.add(key)
                        print('Warning: SOFTIRQ-{} does not exist, default to zero'.format(key))

def parse_SOFTIRQ(dataset):
        softirqs = {'HI':[], 'TIMER':[], 'NET_TX':[], 'NET_RX':[], 'BLOCK':[], 'IRQ_POLL':[], 'TASKLET':[], 'SCHED':[], 'HRTIMER':[], 'RCU':[]}
        nr_cpu = dataset[0]['CPU']['nrcpu']
        isprint = set()
        for record in dataset:
                record_check_add(record['SOFTIRQ'], 'HI', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'TIMER', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'NET_TX', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'NET_RX', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'BLOCK', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'IRQ_POLL', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'TASKLET', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'SCHED', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'HRTIMER', softirqs, nr_cpu, isprint)
                record_check_add(record['SOFTIRQ'], 'RCU', softirqs, nr_cpu, isprint)
        return softirqs

def draw_bar(irq, data, ylim, stage):
        nr_cpu = len(data)
        xlabels = ['cpu{}'.format(i) for i in range(nr_cpu)]
       
        plt.figure(dpi=300, figsize=(16,9))
        
        plt.cla()
        plt.title('SOFTIRQ-{}\ntotal:{}'.format(irq, np.sum(data)))
        plt.xlabel('cpu')
        plt.ylabel('irqs')
        plt.ylim(align(ylim, True))
        plt.ticklabel_format(style='plain')
        plt.xticks(rotation = 45)
        plt.bar(xlabels, data)
        plt.savefig('{}/softirq-{}.jpg'.format(stage, irq)) 
        plt.close()

def draw_softirq_1_1(timestamp, softirqs_total, ylim, stage):
        plt.figure(dpi=300)
        plt.title('SOFTIRQ')
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('irqs')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, softirqs_total['NET_TX'], 'k-', linewidth=1)
        plt.plot(timestamp, softirqs_total['NET_RX'], 'r--', linewidth=1)
        plt.legend(['NET_TX', 'NET_RX'])
        plt.savefig('{}/softirq-1_1.jpg'.format(stage))
        plt.close()

def draw_softirq_1_2(timestamp, softirqs_total, ylim, stage):
        plt.figure(dpi=300)
        plt.title('SOFTIRQ')
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('irqs')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, softirqs_total['BLOCK'], 'g:', linewidth=1)
        plt.plot(timestamp, softirqs_total['TASKLET'], 'b-.', linewidth=1)
        plt.legend(['BLOCK', 'TASKLET'])
        plt.savefig('{}/softirq-1_2.jpg'.format(stage))
        plt.close()

def draw_softirq_1_3(timestamp, softirqs_total, ylim, stage):
        plt.figure(dpi=300)
        plt.title('SOFTIRQ')
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('irqs')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, softirqs_total['HI'], 'k-', linewidth=1)
        plt.plot(timestamp, softirqs_total['IRQ_POLL'], 'g:', linewidth=1)
        plt.plot(timestamp, softirqs_total['HRTIMER'], 'y-', linewidth=1)
        plt.legend(['HI', 'IRQ_POLL', 'HRTIMER'])
        plt.savefig('{}/softirq-1_3.jpg'.format(stage))
        plt.close()

def draw_softirq_1_4(timestamp, softirqs_total, ylim, stage):
        plt.figure(dpi=300)
        plt.title('SOFTIRQ')
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('irqs')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, softirqs_total['TIMER'], 'r--', linewidth=1)
        plt.plot(timestamp, softirqs_total['SCHED'], 'b-.', linewidth=1)
        plt.plot(timestamp, softirqs_total['RCU'], 'm--', linewidth=1)
        plt.legend(['TIMER', 'SCHED', 'RCU'])
        plt.savefig('{}/softirq-1_4.jpg'.format(stage))
        plt.close()

def draw_SOFTIRQ(timestamp, data_before, data_after):
        softirqs_total_before = {'HI':[], 'TIMER':[], 'NET_TX':[], 'NET_RX':[], 'BLOCK':[], 'IRQ_POLL':[], 'TASKLET':[], 'SCHED':[], 'HRTIMER':[], 'RCU':[]}
        softirqs_total_after = {'HI':[], 'TIMER':[], 'NET_TX':[], 'NET_RX':[], 'BLOCK':[], 'IRQ_POLL':[], 'TASKLET':[], 'SCHED':[], 'HRTIMER':[], 'RCU':[]}
        for key in data_before.keys():
                for item in data_before[key]:
                       softirqs_total_before[key].append(np.sum(item))
        for key in data_after.keys():
                for item in data_after[key]:
                       softirqs_total_after[key].append(np.sum(item))

        low = min(np.min(softirqs_total_before['NET_TX']), np.min(softirqs_total_before['NET_RX']), \
                  np.min(softirqs_total_after['NET_TX']), np.min(softirqs_total_after['NET_RX']))
        high = max(np.max(softirqs_total_before['NET_TX']), np.max(softirqs_total_before['NET_RX']), \
                  np.max(softirqs_total_after['NET_TX']), np.max(softirqs_total_after['NET_RX']))
        draw_softirq_1_1(timestamp, softirqs_total_before, (low, high), 'before')
        draw_softirq_1_1(timestamp, softirqs_total_after, (low, high), 'after')

        low = min(np.min(softirqs_total_before['BLOCK']), np.min(softirqs_total_before['TASKLET']), \
                  np.min(softirqs_total_after['BLOCK']), np.min(softirqs_total_after['TASKLET']))
        high = max(np.max(softirqs_total_before['BLOCK']), np.max(softirqs_total_before['TASKLET']), \
                  np.max(softirqs_total_after['BLOCK']), np.max(softirqs_total_after['TASKLET']))
        draw_softirq_1_2(timestamp, softirqs_total_before, (low, high), 'before')
        draw_softirq_1_2(timestamp, softirqs_total_after, (low, high), 'after')

        low = min(np.min(softirqs_total_before['HI']), np.min(softirqs_total_before['IRQ_POLL']), \
                  np.min(softirqs_total_before['HRTIMER']), np.min(softirqs_total_after['HI']), \
                  np.min(softirqs_total_after['IRQ_POLL']), np.min(softirqs_total_after['HRTIMER']))
        high = max(np.max(softirqs_total_before['HI']), np.max(softirqs_total_before['IRQ_POLL']), \
                   np.max(softirqs_total_before['HRTIMER']), np.max(softirqs_total_after['HI']), \
                   np.max(softirqs_total_after['IRQ_POLL']), np.max(softirqs_total_after['HRTIMER']))
        draw_softirq_1_3(timestamp, softirqs_total_before, (low, high), 'before')
        draw_softirq_1_3(timestamp, softirqs_total_after, (low, high), 'after')

        low = min(np.min(softirqs_total_before['TIMER']), np.min(softirqs_total_before['SCHED']), \
                  np.min(softirqs_total_before['RCU']), np.min(softirqs_total_after['TIMER']), \
                  np.min(softirqs_total_after['SCHED']), np.min(softirqs_total_after['RCU']))
        high = max(np.max(softirqs_total_before['TIMER']), np.max(softirqs_total_before['SCHED']), \
                   np.max(softirqs_total_before['RCU']), np.max(softirqs_total_after['TIMER']), \
                   np.max(softirqs_total_after['SCHED']), np.max(softirqs_total_after['RCU']))
        draw_softirq_1_4(timestamp, softirqs_total_before, (low, high), 'before')
        draw_softirq_1_4(timestamp, softirqs_total_after, (low, high), 'after')


        softirq_bar_before = {'HI':[], 'TIMER':[], 'NET_TX':[], 'NET_RX':[], 'BLOCK':[], 'IRQ_POLL':[], 'TASKLET':[], 'SCHED':[], 'HRTIMER':[], 'RCU':[]}
        softirq_bar_after = {'HI':[], 'TIMER':[], 'NET_TX':[], 'NET_RX':[], 'BLOCK':[], 'IRQ_POLL':[], 'TASKLET':[], 'SCHED':[], 'HRTIMER':[], 'RCU':[]}
        sorted_keys = ['HI', 'TIMER', 'NET_TX', 'NET_RX', 'BLOCK', 'IRQ_POLL', 'TASKLET', 'SCHED', 'HRTIMER', 'RCU']
        for key in sorted_keys:
                softirq_bar_before[key] = np.sum(data_before[key], axis=0).tolist()
                softirq_bar_after[key] = np.sum(data_after[key], axis=0).tolist()
        for key in sorted_keys:
                low = min(np.min(softirq_bar_before[key]), np.min(softirq_bar_after[key]))
                high = max(np.max(softirq_bar_before[key]), np.max(softirq_bar_after[key]))
                draw_bar(key, softirq_bar_before[key], (low, high), 'before')
                draw_bar(key, softirq_bar_after[key], (low, high), 'after')
        
