import re                      
s = "1 января 1919 года"
a = re.sub(r'1', 'один', s)   