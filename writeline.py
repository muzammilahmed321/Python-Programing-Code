f = open('myfile.txt', 'w')
lines=['line1\n','\n line2','line3\n']
f.writelines(lines)
f.close()