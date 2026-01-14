#!/usr/bin/python


from pathlib import Path
import numpy as np

class TaskStruct(object):
   def __init__(self):
      """
Note: Un task nu poate sa fie subtask-ul sau personal!
      Un task nu poate fi mostenit de mai multe task-uri
      Un task poate impacta alte task-uri


task-uri permanente, repeate/frecventa/ comenzi: stop, stop perioada, 
conexiuni task-uri (interactiune task)
proprietati scriere comentarii la task
similaritatea dintre task-uri
impartirea pe subtask-uri
procente de indeplinire
sunet de alarma
adauga idei, notite
data crearii 
task-uri temporare
afiseaza task
      """
      self.task_id = None
      self.name = None
      self.data = None
      self.status = None # start, stop, activ, done
      self.link = None # conexiunea cu alte task-uri, clasa separata ce are comment pentru ce este conexiunea
      self.subtasks = None  # list task_id
      self.progres = None   # cate subtaskuri sunt inchise
      self.parent_task = None # task_id
      self. # prioritatea task-ului, prioritatea in afisarea task-ului






