#!/bin/bash
if [ ! -d "/hadoop/dfs/name/current" ]; then
  echo "NameNode is not formatted. Formatting..."
  /opt/hadoop/bin/hdfs namenode -format -force -nonInteractive
fi
echo "Starting NameNode..."
/opt/hadoop/bin/hdfs namenode
