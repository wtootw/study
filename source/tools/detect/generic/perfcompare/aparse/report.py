from  jinja2 import FileSystemLoader, Environment
import subprocess

def report(args, disk_before=None, disk_after=None, proc_before=None, proc_after=None):
        env = Environment(loader=FileSystemLoader('./'))
        nr_node = len(args.before)
        report_templete = 'base.html' if nr_node == 1 else 'cluster.html'
        template = env.get_template(report_templete) 
        arch_before = args.before[0].split('.json')[0].split('-')[-1]
        arch_after = args.after[0].split('.json')[0].split('-')[-1]
        hostname_before, hostname_after = '', ''
        for idx in range(nr_node):
                if '/' in args.before[idx]:
                        hostname_before += args.before[idx].split('.json')[0].split('-'+arch_before)[0].split('/')[-1] + '\n'
                else:
                        hostname_before += args.before[idx].split('.json')[0].split('-'+arch_before)[0] + '\n'
                if '/' in args.after[idx]:
                        hostname_after += args.after[idx].split('.json')[0].split('-'+arch_after)[0].split('/')[-1] + '\n'
                else:
                        hostname_after += args.after[idx].split('.json')[0].split('-'+arch_after)[0] + '\n'
                report_name = arch_before+'-'+arch_after

        if args.pid_before is not None and args.pid_after is not None:
                if len(args.pid_before) != len(args.pid_after):
                        print("please input correct pid")
                        exit(-1)
                has_proc = True 
                with open('report.html', 'w+') as f:
                        html_report = template.render(disk_before = disk_before,
                                                      disk_after = disk_after,
                                                      hostname_before = hostname_before,
                                                      arch_before = arch_before,
                                                      hostname_after = hostname_after,
                                                      arch_after = arch_after,
                                                      has_proc=has_proc,
                                                      procs_before=proc_before,
                                                      procs_after=proc_after,
                                                      nr_proc=len(args.pid_before)+1)
                        f.write(html_report)
        else:
                has_proc = False 
                with open('report.html', 'w+') as f:
                        html_report = template.render(disk_before = disk_before,
                                                      disk_after = disk_after,
                                                      hostname_before = hostname_before,
                                                      arch_before = arch_before,
                                                      hostname_after = hostname_after,
                                                      arch_after = arch_after,
                                                      has_proc=has_proc)
                        f.write(html_report)

        subprocess.run('mkdir report-{0} && mv before report-{0} && mv after report-{0} && mv report.html report-{0} && mv report.pdf report-{0} && mv report.xlsx report-{0}'.format(report_name), shell=True)
        subprocess.run('tar -zcvf report-{0}.tar.gz report-{0} > /dev/null && rm -rf report-{0}'.format(report_name), shell=True)
