#!/bin/bash
# Force cleanup of DataNode data to avoid ClusterID mismatch with NameNode
# (Since NameNode might reformat on restart)
if [ -d "/hadoop/dfs/data/current" ]; then
    echo "Cleaning up old DataNode data..."
    rm -rf /hadoop/dfs/data/*
fi

echo "Starting DataNode..."
/opt/hadoop/bin/hdfs datanode
