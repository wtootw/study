#!/bin/python3

import sys
import re
#import matplotlib.pyplot as plt
import numpy as np
from tools import align

def parse_DSK(dataset):
    interval = dataset[1]['timestamp']-dataset[0]['timestamp']
    perdisk = dict()
    disk_name = []

    for record in dataset:
        nrdisk = len(record['DSK'])
        for per_disk in record['DSK']:
                disk_name.append(per_disk['dskname'])
        break

    avque = []
    nread = []
    nrsect = []
    ndiscrd = []
    nwrite = []
    nwsect = []

    for record in dataset:
        for per_disk in record['DSK']:
            avque.append(per_disk['avque'])
            nread.append(per_disk['nread']/interval)
            nrsect.append(per_disk['nrsect']*512/(interval*1024*1024))
            ndiscrd.append(per_disk['ndiscrd']/interval)
            nwrite.append(per_disk['nwrite']/interval)
            nwsect.append(per_disk['nwsect']*512/(interval*1024*1024))

    peravque = [[] for _ in range(nrdisk)]
    pernread = [[] for _ in range(nrdisk)]
    pernrsect = [[] for _ in range(nrdisk)]
    perndiscrd = [[] for _ in range(nrdisk)]
    pernwrite = [[] for _ in range(nrdisk)]
    pernwsect = [[] for _ in range(nrdisk)]

    _peravque = [[] for _ in range(nrdisk)]
    _pernread = [[] for _ in range(nrdisk)]
    _pernrsect = [[] for _ in range(nrdisk)]
    _perndiscrd = [[] for _ in range(nrdisk)]
    _pernwrite = [[] for _ in range(nrdisk)]
    _pernwsect = [[] for _ in range(nrdisk)]

    for i in range(0, len(avque)):
        _peravque[i % nrdisk].append(avque[i])
        _pernread[i % nrdisk].append(nread[i])
        _pernrsect[i % nrdisk].append(nrsect[i])
        _perndiscrd[i % nrdisk].append(ndiscrd[i])
        _pernwrite[i % nrdisk].append(nwrite[i])
        _pernwsect[i % nrdisk].append(nwsect[i])

    diskmap = dict()
    for idx in range(0, len(disk_name)):
        diskmap[disk_name[idx]] = idx
    disk_name.sort()
    for idx in range(0, len(disk_name)):
        peravque[idx] = _peravque[diskmap[disk_name[idx]]]
        pernread[idx] = _pernread[diskmap[disk_name[idx]]]
        pernrsect[idx] = _pernrsect[diskmap[disk_name[idx]]]
        perndiscrd[idx] = _perndiscrd[diskmap[disk_name[idx]]]
        pernwrite[idx] = _pernwrite[diskmap[disk_name[idx]]]
        pernwsect[idx] = _pernwsect[diskmap[disk_name[idx]]]

    perdisk['avque'] = peravque
    perdisk['nread'] = pernread
    perdisk['nrsect'] = pernrsect
    perdisk['ndiscrd'] = perndiscrd
    perdisk['nwrite'] = pernwrite
    perdisk['nwsect'] = pernwsect


    return nrdisk, disk_name, perdisk

def draw_avque(timestamp, data, diskname, i, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('[{}] IO Stats\navque Min: {:.1f} Max: {:.1f} Avg: {:.1f}'.format(diskname[i], np.min(data['avque'][i]), np.max(data['avque'][i]), np.mean(data['avque'][i])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('time_in_queue (ms)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['avque'][i], 'k-', linewidth=1)
    plt.legend(['avque'])
    plt.savefig('{}/{}_avque.jpg'.format(stage, diskname[i]))
    plt.close()

def draw_io_status1(timestamp, data, diskname, i, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('{} IOPS\nread Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  write Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  discard Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                .format(diskname[i], np.min(data['nread'][i]), np.max(data['nread'][i]), np.mean(data['nread'][i]),\
                np.min(data['nwrite'][i]), np.max(data['nwrite'][i]), np.mean(data['nwrite'][i]),\
                np.min(data['ndiscrd'][i]), np.max(data['ndiscrd'][i]), np.mean(data['ndiscrd'][i])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('IOPS')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['nread'][i], 'k-', linewidth=1)
    plt.plot(timestamp, data['nwrite'][i], 'g-', linewidth=1)
    plt.plot(timestamp, data['ndiscrd'][i], 'r--', linewidth=1)
    plt.legend(['read', 'write', 'discard'])
    plt.savefig('{}/{}_io_status1.jpg'.format(stage, diskname[i]))
    plt.close()

def draw_io_status2(timestamp, data, diskname, i, ylim, stage):
    plt.figure(dpi=300, figsize=(16,9))
    plt.title('{} BandWidth\n\
                read Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  write Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                .format(diskname[i], np.min(data['nrsect'][i]), np.max(data['nrsect'][i]), np.mean(data['nrsect'][i]),\
                np.min(data['nwsect'][i]), np.max(data['nwsect'][i]), np.mean(data['nwsect'][i])))
    plt.ticklabel_format(style='plain')
    plt.xlabel('time (s)')
    plt.ylabel('BandWidth (MB/s)')
    plt.ylim(align(ylim))
    plt.grid(linestyle = '--')
    plt.plot(timestamp, data['nrsect'][i], 'k-', linewidth=1)
    plt.plot(timestamp, data['nwsect'][i], 'g--', linewidth=1)
    plt.legend(['read', 'write'])
    plt.savefig('{}/{}_io_status2.jpg'.format(stage, diskname[i]))
    plt.close()

def draw_all_io_status1(timestamp, data, ylim, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('AllDisk IOPS\nread Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  write Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  discard Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                .format(np.min(data['nread']), np.max(data['nread']), np.mean(data['nread']),\
                np.min(data['nwrite']), np.max(data['nwrite']), np.mean(data['nwrite']),\
                np.min(data['ndiscrd']), np.max(data['ndiscrd']), np.mean(data['ndiscrd'])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('IOPS')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['nread'], 'k-', linewidth=1)
        plt.plot(timestamp, data['nwrite'], 'g-', linewidth=1)
        plt.plot(timestamp, data['ndiscrd'], 'r--', linewidth=1)
        plt.legend(['read', 'write', 'discard'])
        plt.savefig('{}/alldisk_io_status1.jpg'.format(stage))
        plt.close()

def draw_all_io_status2(timestamp, data, ylim, stage):
        plt.figure(dpi=300, figsize=(16,9))
        plt.title('AllDisk BandWidth\n\
                read Min: {:.1f} Max: {:.1f} Avg: {:.1f}  |  write Min: {:.1f} Max: {:.1f} Avg: {:.1f}'\
                .format(np.min(data['nrsect']), np.max(data['nrsect']), np.mean(data['nrsect']),\
                np.min(data['nwsect']), np.max(data['nwsect']), np.mean(data['nwsect'])))
        plt.ticklabel_format(style='plain')
        plt.xlabel('time (s)')
        plt.ylabel('BandWidth (MB/s)')
        plt.ylim(align(ylim))
        plt.grid(linestyle = '--')
        plt.plot(timestamp, data['nrsect'], 'k-', linewidth=1)
        plt.plot(timestamp, data['nwsect'], 'g--', linewidth=1)
        plt.legend(['read', 'write'])
        plt.savefig('{}/alldisk_io_status2.jpg'.format(stage))
        plt.close()

def draw_all_disk(timestamp, data_before, data_after, nrdisk):
        n = len(timestamp)
        data0 = [0 for _ in range(n)]
        before, after = dict(), dict()

        before['nread'] = np.add(data0, data_before['nread'][0])
        before['nwrite'] = np.add(data0, data_before['nwrite'][0])
        before['ndiscrd'] = np.add(data0, data_before['ndiscrd'][0])
        before['nrsect'] = np.add(data0, data_before['nrsect'][0])
        before['nwsect'] = np.add(data0, data_before['nwsect'][0])

        after['nread'] = np.add(data0, data_after['nread'][0])
        after['nwrite'] = np.add(data0, data_after['nwrite'][0])
        after['ndiscrd'] = np.add(data0, data_after['ndiscrd'][0])
        after['nrsect'] = np.add(data0, data_after['nrsect'][0])
        after['nwsect'] = np.add(data0, data_after['nwsect'][0])

        for i in range(1, nrdisk):
                before['nread'] = np.add(before['nread'], data_before['nread'][i])
                before['nwrite'] = np.add(before['nwrite'], data_before['nwrite'][i])
                before['ndiscrd'] = np.add(before['ndiscrd'], data_before['ndiscrd'][i])
                before['nrsect'] = np.add(before['nrsect'], data_before['nrsect'][i])
                before['nwsect'] = np.add(before['nwsect'], data_before['nwsect'][i])

                after['nread'] = np.add(after['nread'], data_after['nread'][i])
                after['nwrite'] = np.add(after['nwrite'], data_after['nwrite'][i])
                after['ndiscrd'] = np.add(after['ndiscrd'], data_after['ndiscrd'][i])
                after['nrsect'] = np.add(after['nrsect'], data_after['nrsect'][i])
                after['nwsect'] = np.add(after['nwsect'], data_after['nwsect'][i])

        low = min(np.min(before['nread']), np.min(before['ndiscrd']), \
                  np.min(before['nwrite']), np.min(after['nread']), \
                  np.min(after['ndiscrd']), np.min(after['nwrite']))
        high = max(np.max(before['nread']), np.max(before['ndiscrd']), \
                  np.max(before['nwrite']), np.max(after['nread']), \
                  np.max(after['ndiscrd']), np.max(after['nwrite']))
        draw_all_io_status1(timestamp, before, (low, high), 'before')
        draw_all_io_status1(timestamp, after, (low, high), 'after')

        low = min(np.min(before['nrsect']), np.min(before['nwsect']), \
                  np.min(after['nrsect']), np.min(after['nwsect']))
        high = max(np.max(before['nrsect']), np.max(before['nwsect']), \
                  np.max(after['nrsect']), np.max(after['nwsect']))
        draw_all_io_status2(timestamp, before, (low, high), 'before')
        draw_all_io_status2(timestamp, after, (low, high), 'after')

def draw_dsk(timestamp, data_before, diskname_before, nrdisk_before, data_after, diskname_after, nrdisk_after):
    if nrdisk_before != nrdisk_after:
        print("Warning: nrdisk_before != nrdisk_after")
        sys.exit(0)
    nrdisk=nrdisk_before

    draw_all_disk(timestamp, data_before, data_after, nrdisk)

    for i in range(0, nrdisk):
        low = min(np.min(data_before['avque'][i]), np.min(data_after['avque'][i]))
        high = max(np.max(data_before['avque'][i]), np.max(data_after['avque'][i]))
        draw_avque(timestamp, data_before, diskname_before, i, (low, high), 'before')
        draw_avque(timestamp, data_after, diskname_after, i, (low, high), 'after')
    
    for i in range(0, nrdisk):
        low = min(np.min(data_before['nread'][i]), np.min(data_before['ndiscrd'][i]), \
                  np.min(data_before['nwrite'][i]), np.min(data_after['nread'][i]), \
                  np.min(data_after['ndiscrd'][i]), np.min(data_after['nwrite'][i]))
        high = max(np.max(data_before['nread'][i]), np.max(data_before['ndiscrd'][i]), \
                  np.max(data_before['nwrite'][i]), np.max(data_after['nread'][i]), \
                  np.max(data_after['ndiscrd'][i]), np.max(data_after['nwrite'][i]))
        draw_io_status1(timestamp, data_before, diskname_before, i, (low, high), 'before')
        draw_io_status1(timestamp, data_after, diskname_after, i, (low, high), 'after')


    for i in range(0, nrdisk):
        low = min(np.min(data_before['nrsect'][i]), np.min(data_before['nwsect'][i]), \
                  np.min(data_after['nrsect'][i]), np.min(data_after['nwsect'][i]))
        high = max(np.max(data_before['nrsect'][i]), np.max(data_before['nwsect'][i]), \
                  np.max(data_after['nrsect'][i]), np.max(data_after['nwsect'][i]))
        draw_io_status2(timestamp, data_before, diskname_before, i, (low, high), 'before')
        draw_io_status2(timestamp, data_after, diskname_after, i, (low, high), 'after')

