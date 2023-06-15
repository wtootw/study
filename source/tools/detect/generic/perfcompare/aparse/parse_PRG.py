#!/bin/python3

ProcInfo = {'before':{}, 'after':{}, 'common':{}}
HostName = {'before':[], 'after':[]}

def getkey(elem):
        return elem[0]

def parse_PRG(dataset, stage='common'):
        tmp = set()
        proc_info = list()
        for record in dataset:
                for prg in record['PRG']:
                        item = (prg['pid'], prg['name'], prg['cmdline'])
                        if(item[2] != '()'):
                                tmp.add(item)                                
        
        for item in tmp:
                proc_info.append(item)
        proc_info.sort(key=getkey)
        
        for item in proc_info:
                ProcInfo[stage][item[0]] = (item[1], item[2])

def show_ProcInfo(stage='common'):               
        print('{:<10s} {:<20s} {}'.format('PID', 'NAME', 'CMD'))
        for key in ProcInfo[stage]:
                print('{:<10d} {:<20s} {}'.format(key, ProcInfo[stage][key][0], ProcInfo[stage][key][1]))

def get_ProcName(pid, stage='common'):
        return ProcInfo[stage][pid]

def parse_hostname(args):
        nr_node = len(args.before)
        arch_before = args.before[0].split('.json')[0].split('-')[-1]
        arch_after = args.after[0].split('.json')[0].split('-')[-1]
        for idx in range(nr_node):
                if '/' in args.before[idx]:
                        HostName['before'].append(args.before[idx].split('.json')[0].split('-'+arch_before)[0].split('/')[-1])
                else:
                        HostName['before'].append(args.before[idx].split('.json')[0].split('-'+arch_before)[0])
                arch_after = args.after[idx].split('.json')[0].split('-')[-1]
                if '/' in args.after[idx]:
                        HostName['after'].append(args.after[idx].split('.json')[0].split('-'+arch_after)[0].split('/')[-1])
                else:
                        HostName['after'].append(args.after[idx].split('.json')[0].split('-'+arch_after)[0])
        return HostName
