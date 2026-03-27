# Databricks notebook source
dbutils.jobs.taskValues.set(key='bad_records', value=5)
print("Clean data task")
