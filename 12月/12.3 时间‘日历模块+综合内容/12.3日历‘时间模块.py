#日历模块
import calendar
#1 年日历
#print(calendar.calendar(2025))
#2 月日历
print(calendar.month(2025,12))
#3 闰年
print(calendar.isleap(2024))
#4 统计闰年个数
print(calendar.leapdays(2006,2025))

#时间模块
import time
#1 时间戳
print(time.time())
#2 时间元组
print(time.localtime(time.time()))
#3 时间标准化模式
print(time.asctime(time.localtime()))
#4 自定义格式化时间
ftime = '%Y-%m-%d %H:%M:%S'
print(time.strftime(ftime,time.localtime()))