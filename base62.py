#!/usr/bin/env python3
"""base62 - Base62 encoder/decoder. Zero deps."""
import sys,string
CHARS=string.digits+string.ascii_letters
def encode(n):
    if n==0:return'0'
    r=[]
    while n:r.append(CHARS[n%62]);n//=62
    return''.join(reversed(r))
def decode(s):
    n=0
    for c in s:n=n*62+CHARS.index(c)
    return n
def main():
    if len(sys.argv)<2:print('Usage: base62.py <encode|decode> <value>');sys.exit(1)
    if sys.argv[1]=='encode':print(encode(int(sys.argv[2])))
    elif sys.argv[1]=='decode':print(decode(sys.argv[2]))
if __name__=='__main__':main()
