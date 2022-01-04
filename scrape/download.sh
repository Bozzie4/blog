#!/bin/bash
cat urls.txt | while read line
do
   # do something with $line here
  curl -O $line
done