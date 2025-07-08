# Matplotlib Markers

import matplotlib.pyplot as plt
import numpy as np

xpoint = np.array([1,2,3,4])
ypoint = np.array([5,5,8,2])

plt.plot(xpoint,ypoint, marker = 'o') # will display lines with dot at joint
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20) # by adding ms we can add joint size
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20, mec = 'r') # by adding mec we can add joint outer color
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20, mfc = 'r') # by adding mec we can add joint inner/whole color
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20, mfc = 'r', mec = 'r') # using both mec and mfc
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20, mec = '#4CAF50', mfc = '#4CAF50') # we can use hex colour also
plt.show()

plt.plot(xpoint,ypoint, marker = 'o', ms= 20, mec = 'hotpink', mfc = 'hotpink') # we can use predefine colour name also 
plt.show()

#Joint Reference
'''
'o'	Circle
'*'	Star	
'.'	Point	
','	Pixel	
'x'	X	
'X'	X (filled)	
'+'	Plus	
'P'	Plus (filled)	
's'	Square	
'D'	Diamond	
'd'	Diamond (thin)	
'p'	Pentagon	
'H'	Hexagon	
'h'	Hexagon	
'v'	Triangle Down	
'^'	Triangle Up	
'<'	Triangle Left	
'>'	Triangle Right	
'1'	Tri Down	
'2'	Tri Up	
'3'	Tri Left	
'4'	Tri Right	
'|'	Vline	
'_'	Hline
'''

# We can also use the shortcut string notation parameter to specify the marker.
# This parameter is also called fmt, and is written with this syntax:
# marker|line|color

plt.plot(xpoint,ypoint, 'o:r') # where o means dot at joint, : means dotted lines and r means  red color
plt.show()

#Line Reference
'''
'-'	Solid line	
':'	Dotted line	
'--'	Dashed line	
'-.'	Dashed/dotted line
'''

#Color Reference
'''
'r'	Red	
'g'	Green	
'b'	Blue	
'c'	Cyan	
'm'	Magenta	
'y'	Yellow	
'k'	Black	
'w'	White
'''



































