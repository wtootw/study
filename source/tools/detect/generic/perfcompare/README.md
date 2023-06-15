# 功能说明
环境变更前后proc参数对比工具

# 使用说明
```
Usage: ./perfcompare.sh [trace|parse] [options]
trace: 抓取proc参数并记录到日志文件
       options:
              第一个参数表示采样间隔,默认10秒
              第二个参数表示总采样次数,默认100次
parse: 解析抓取的proc参数生成对比报告
       options:
              --list 列出日志文件中所有进程信息,便于用户选择特定进程
              --before 指定做对比的日志文件
              --after  指定被对比的日志文件
              --pid_before 指定做对比的特定进程
              --pid_after  指定被对比的特定进程
              --interval   指定解析的时间区间(秒),格式为 --interval start stop
example:
       ./perfcompare.sh trace
       ./perfcompare.sh parse --before trace/a.json --after trace/b.json
       perfcompare/output目录下存放结果
```

# 使用示例
./perfcompare.sh trace 2 10 每隔2秒抓取一次proc参数,总共抓取10次(20秒)
./prefcompare.sh parse --before atrace/nu1n01307.sqa.nu8-x86_64.json.0615-1521 --after atrace/nu1n01307.sqa.nu8-x86_64.json.0615-1522 
```
#tree output/
output/
├── after
│   └── after_info.json
└── before
    └── before_info.json

#cat output/before/before_info.json | head -n9
{
    "CPU": {
        "SystemTime": {
            "avg": 0.1,
            "min": 0.1,
            "max": 0.2,
            "info": "CPU\u5185\u6838\u6001\u8fd0\u884c\u65f6\u95f4\u5360\u6bd4. \u8d8a\u5927\u8868\u793aCPU\u5728\u5185\u6838\u6001\u8fd0\u884c\u65f6\u95f4\u5360\u6bd4\u8d8a\u5927",
            "source": "/proc/stat"
        },

#cat output/after/after_info.json | head -n10
{
    "CPU": {
        "SystemTime": {
            "avg": 0.2,
            "min": 0.1,
            "max": 0.3,
            "info": "CPU\u5185\u6838\u6001\u8fd0\u884c\u65f6\u95f4\u5360\u6bd4. \u8d8a\u5927\u8868\u793aCPU\u5728\u5185\u6838\u6001\u8fd0\u884c\u65f6\u95f4\u5360\u6bd4\u8d8a\u5927",
            "source": "/proc/stat"
        },

```
