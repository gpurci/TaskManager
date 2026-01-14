#!/usr/bin/python


from pathlib import Path
import pandas as pd
import numpy as np
import bs4 as bs
import lxml

from man.task_struct import *

class TaskIO(object):
   def __init__(self, filename):
      self.filename = filename

   def readStruct(self, task_id):
      text = Path(self.filename).read_text()
      soup = bs.BeautifulSoup(text, features="xml")
      obj = soup.find(attrs={"id":task_id})
      if ((obj is not None) and (len(obj) > 0)):
         print(obj)
         task_struct_obj = TaskStruct()
         task_struct_obj.task_id = obj["id"]
         task_struct_obj.name = obj["name"]
         task_struct_obj.data = obj["data"]
         task_struct_obj.status = obj["status"]
         task_struct_obj.link = obj["link"]
         task_struct_obj.progres = obj["progres"]
         task_struct_obj.parent_task = obj["parent_task"]
      else:
         task_struct_obj = None
      return task_struct_obj

   def saveStruct(self, task_struct_obj):
      text_xml = """<?xml version="1.0" encoding="utf-8"?>
<labels version='0.1' generator='TM'>
   <main>
   </main>
</labels>
      """
      soup = bs.BeautifulSoup(text_xml, features="xml")
      
      main_tag = soup.main # get main tag
      # make node tag, with id and node coordinate
      attrs = dict(
                  id=task_struct_obj.task_id,
                  name=task_struct_obj.name,
                  data=task_struct_obj.data,
                  status=task_struct_obj.status,
                  link=task_struct_obj.link,
                  progres=task_struct_obj.progres,
                  parent_task=task_struct_obj.parent_task,
               )
      node_tag = soup.new_tag("task_struct", attrs=attrs)
      # put node tag to tree tag
      main_tag.append(node_tag)

      text_xml = soup.prettify()
      Path(self.filename).write_text(text_xml)
