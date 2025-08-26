# import time
# timestamp=time.strftime('%m')
# print(timestamp)
# timestamp=int(time.strftime('%I'))
# print(timestamp)
# timestamp=int(time.strftime('%M'))
# print(timestamp)
# timestamp=int(time.strftime('%S'))
# print(timestamp)
from time import localtime,strftime
print(strftime("%a, %d %b %Y %I:%M:%S +0000",localtime()))
import calendar
a=calendar.setfirstweekday(calendar.SUNDAY)
calendar.weekday(2003,10,4)