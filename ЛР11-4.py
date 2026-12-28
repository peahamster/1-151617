import re                                 
s = "Время: 08:20, 42:63, 23:59, 00:00"    
times = re.findall(r'\b([01]\d|2[0-3]):[0-5]\d\b', s) 
