#!/usr/bin/python3
with open('ip.list', 'r') as file:
     for line in file:
          print(line.rstrip())
