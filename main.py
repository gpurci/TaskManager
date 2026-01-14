#!/usr/bin/python

from tkinter import *
import tkinter as tk
from tkinter import messagebox

from manager.key_press_man import *

class FrameManager(object) :
   def __init__(self, window: object) :
      window_menu = Frame(window, height=10)
      window_menu.pack(side=TOP)
      self.window_menu = window_menu

      work_window = Frame(window)
      work_window.pack(side=BOTTOM)

      self.frame_files = Frame(work_window, height=800, width=50, bd=5)
      self.frame_files.pack(side=LEFT)

      self.frame_tools = Frame(work_window)
      self.frame_tools.pack(side=TOP)

      self.frame_image = Frame(work_window)
      self.frame_image.pack(side=LEFT)

      self.frame_select_object = Frame(work_window)
      self.frame_select_object.pack(side=LEFT)

      self.frame_text_description = Frame(self.frame_image)
      self.frame_text_description.pack(side=BOTTOM)

      self.frame_edit_button = Frame(work_window)
      self.frame_edit_button.pack(side=LEFT)


class Application(Frame) :

   def none_fn(self) :
      print("none_fn {}".format("test"))
      pass

   def menubar_fn(self) :
      self.menubar = Menu(self)
      self.filemenu = Menu(self.menubar, tearoff=0)
      self.filemenu.add_command(label="Open", command=MenuOpenFrame(self.path_man))
      self.filemenu.add_command(label="Save", command=self.__save)
      self.filemenu.add_command(label="Save as...", command=self.none_fn)
      self.filemenu.add_command(label="Destination", command=MenuDestinationFrame(self.path_man))

      self.filemenu.add_separator()
      o_folder_structure = FolderStructure(self.object_man, self.import_frame)
      # add a submenu
      sub_menu_import = Menu(self.filemenu, tearoff=0)
      sub_menu_import.add_command(label="Folder structure", command=o_folder_structure.import_frame)
      o_yolo_v5_format = YoloV5Format(self.object_man, self.import_frame)
      sub_menu_import.add_command(label="Yolo v5 format", command=o_yolo_v5_format.import_frame)
      o_run_extern_import = RunExternImport(self.path_man, self.object_man, self.import_frame)
      sub_menu_import.add_command(label="...", command=o_run_extern_import.run)

      # add a submenu
      sub_menu_export = Menu(self.filemenu, tearoff=0)
      sub_menu_export.add_command(label="Folder structure", command=None) # to do
      sub_menu_export.add_command(label="Yolo v5 format", command=None) # to do
      sub_menu_export.add_separator()
      o_resampling = Resampling(self.resolution_man, self.user_man, self.object_man, self.export_frame)
      sub_menu_export.add_command(label="Resampling", command=o_resampling.export_frame)
      sub_menu_export.add_separator()
      #o_crop_resampling = CropResampling(self.resolution_man, self.user_man, self.object_man, self.export_frame)
      sub_menu_export.add_command(label="CropResampling", command=None)
      o_rand_crop_resampling = RandPointCropResampling(self.resolution_man, self.user_man, self.object_man, self.export_frame)
      sub_menu_export.add_command(label="RandCropResampling", command=o_rand_crop_resampling.export_frame)
      sub_menu_export.add_separator()
      o_five_point_crop_resampling = FivePointCropResampling(self.resolution_man, self.user_man, self.object_man, self.export_frame)
      sub_menu_export.add_command(label="FivePointCropResampling", command=o_five_point_crop_resampling.export_frame)
      sub_menu_export.add_separator()
      o_extern_export = ExternExport(self.resolution_man, self.user_man, self.object_man, self.export_frame)
      o_extern_export.set_RunExternExport(self.read_extern_script.get_Export())
      sub_menu_export.add_command(label="Extern", command=o_extern_export.export_frame)

      self.filemenu.add_cascade(label="Import", menu=sub_menu_import)
      self.filemenu.add_separator()
      self.filemenu.add_cascade(label="Export", menu=sub_menu_export)
      self.filemenu.add_separator()
      self.filemenu.add_command(label="Exit", command=self.quit)
      self.menubar.add_cascade(label="File", menu=self.filemenu)
      self.editmenu = Menu(self.menubar, tearoff=0)
      self.editmenu.add_command(label="Cut", command=self.none_fn)
      self.editmenu.add_command(label="Undo", command=self.none_fn)
      self.editmenu.add_command(label="Zoom", command=self.none_fn)
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Change storage format", command=self.change_storage_format.change)
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Change user name", command=self.change_user_name.change)
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Change resolution", command=ChangeResolutionMenu(self.resolution_man))
      self.editmenu.add_command(label="Change decoder resolution", command=ChangeDecoderResolutionMenu(self.resolution_man))
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Update objects for user", command=self.object_man.update_user)
      self.editmenu.add_command(label="Update objects", command=self.object_man.update)
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Change extern: Image procesing", command=self.read_extern_script.read_image_proccesing)
      self.editmenu.add_command(label="Change extern: Image matching",  command=self.read_extern_script.read_image_match)
      self.editmenu.add_command(label="Change extern: Object detect",   command=self.read_extern_script.read_object_detection)
      self.editmenu.add_command(label="Change extern: Copy object",     command=self.read_extern_script.read_copy_object)
      self.editmenu.add_command(label="Change extern: Mouse motion",    command=self.read_extern_script.read_mouse_motion)
      self.editmenu.add_command(label="Change extern: Export",          command=self.read_extern_script.read_export)
      self.editmenu.add_command(label="Change extern: Read",            command=self.read_extern_script.read_extern_read)
      self.editmenu.add_separator()
      self.editmenu.add_command(label="Delete", command=self.quit)
      self.menubar.add_cascade(label="Edit", menu=self.editmenu)

      self.toolsmenu = Menu(self.menubar, tearoff=0)
      self.toolsmenu.add_command(label="ObjectDetect", command=self.run_detect_script.folder_detector)
      o_SimilarityTarget = SimilarityTarget(self.path_man, self.object_man, self.notebook_man)
      self.toolsmenu.add_command(label="ObjectSimilarity", command=o_SimilarityTarget.detect_all)
      self.toolsmenu.add_command(label="ScreenScan", command=PanoramaFrame(self.windows, self.path_man, self.notebook_man))
      self.menubar.add_cascade(label="Tools", menu=self.toolsmenu)

      self.findmenu = Menu(self.menubar, tearoff=0)
      self.findmenu.add_command(label="Find object by name", command=FindObjectInFilesMenu(self.path_man, self.select_filename_man))
      self.findmenu.add_separator()
      self.findmenu.add_command(label="Find filename", command=FindFilenameMenu(self.path_man, self.select_filename_man))
      self.findmenu.add_separator()
      o_find_files_by_obj_size = FindFilesByObjectSizeMenu(self.path_man, self.select_filename_man)
      self.findmenu.add_command(label="Find files with object size more that ...", command=o_find_files_by_obj_size.more_that)
      self.findmenu.add_command(label="Find files with object size less that ...", command=o_find_files_by_obj_size.less_that)
      self.findmenu.add_separator()
      self.findmenu.add_command(label="Find object freq", command=FindObjectFreqMenu(self.windows, self.object_man))
      self.findmenu.add_separator()
      o_find_obj_by_freq = FindObjectByFreqMenu(self.windows, self.object_man, self.path_man, self.select_filename_man)
      self.findmenu.add_command(label="Find object with freq more that ...", 
                                 command=o_find_obj_by_freq.more_that)
      self.findmenu.add_command(label="Find object with freq less that ...", 
                                 command=o_find_obj_by_freq.less_that)
      self.findmenu.add_command(label="Find object with freq equal to ...", 
                                 command=o_find_obj_by_freq.equal_to)

      self.menubar.add_cascade(label="Find", menu=self.findmenu)

      self.viewmenu = Menu(self.menubar, tearoff=0)
      _obj_show_one_file_all_object = ShowOneFilenameForAllObjectsMenu(self.windows, self.object_man, self.path_man)
      self.viewmenu.add_command(label="Show one filename for all object", command=_obj_show_one_file_all_object.find)
      self.viewmenu.add_command(label="Show one filename for all object with input suffix", command=_obj_show_one_file_all_object.find_input_suffix)
      self.viewmenu.add_separator()
      _obj_show_all_files_object = ShowAllFilenamesByObjectMenu(self.windows, self.object_man, self.path_man)
      self.viewmenu.add_command(label="Show all filenames for one object", command=_obj_show_all_files_object.find)
      self.viewmenu.add_command(label="Show all filenames for one object with input suffix", command=_obj_show_all_files_object.find_input_suffix)
      self.viewmenu.add_separator()
      self.viewmenu.add_command(label="Show all filenames for opened tabs", command=ShowFilenamesOpenTabsMenu(self.windows, self.notebook_man))
      self.menubar.add_cascade(label="View", menu=self.viewmenu)


      self.externrunmenu = Menu(self.menubar, tearoff=0)
      # add a submenu
      self.submenu_extern_image_processing = Menu(self.externrunmenu, tearoff=0)
      self.submenu_extern_image_processing.add_command(label="test", command=None) # to do


      self.externrunmenu.add_cascade(label="ImageProcessing", menu=self.submenu_extern_image_processing)
      self.externrunmenu.add_separator()
      self.menubar.add_cascade(label="RunExtern", menu=self.externrunmenu)

      self.helpmenu = Menu(self.menubar, tearoff=0)
      self.helpmenu.add_command(label="Help Index", command=self.quit)
      self.helpmenu.add_command(label="About...", command=self.quit)
      self.menubar.add_cascade(label="Help", menu=self.helpmenu)

      root.config(menu=self.menubar)

   def set_windows(self) :
      self.description_frame.set_windows(self.frame_man.frame_text_description)
      self.select_object_man.set_windows(self.frame_man.frame_select_object)

      self.select_filename_man.set_windows(self.frame_man.frame_files)

      self.tools_frame.set_windows(self.frame_man.frame_tools)

      rank_dataset_frame = Frame(self.frame_man.frame_image)
      rank_dataset_frame.pack(side=TOP)
      self.rating_frame.set_windows(rank_dataset_frame)

      # notebook_frame = Frame(self.frame_man.frame_image)
      # notebook_frame.pack( side = TOP )

      notebook_frame = LabelFrame(self.frame_man.frame_image, text="Work tab")
      notebook_frame.pack(side=TOP, fill="both", expand="yes")

      self.notebook_frame.set_windows(notebook_frame)

      dataset_frame = Frame(self.frame_man.frame_image)
      dataset_frame.pack(side=BOTTOM)
      self.edit_frame.set_windows(dataset_frame)

   def config(self) :
      self.description_frame.set_dimension(self.dataset_dim)

      self.select_filename_man.set_PathManager(self.path_man)
      self.select_filename_man.set_NotebookFrame(self.notebook_frame)
      self.select_filename_man.set_ShowFrame(self.show_frame)

      self.select_object_man.set_ObjectManager(self.object_man)
      self.select_object_man.set_user_name(self.user_man.get_user_name())

      self.edit_frame.set_dimension(self.dataset_dim)
      self.edit_frame.set_EditManager(self.edit_man)
      self.edit_frame.set_ToolsFrame(self.tools_frame)

      self.edit_man.set_EditFrame(self.edit_frame)
      self.edit_man.set_ShowFrame(self.show_frame)
      self.edit_man.set_ObjectManager(self.object_man)

      self.path_man.set_ResolutionManager(self.resolution_man)
      self.path_man.set_SelectFilenameMan(self.select_filename_man)

      self.resolution_man.set_path_parent(self.path_man.get_description_path())

      self.tools_man.set_PathManager(self.path_man)
      self.tools_man.set_NotebookManager(self.notebook_man)
      self.tools_man.set_EditManager(self.edit_man)
      self.tools_man.set_RunExternScript(self.run_detect_script)
      self.tools_man.set_RunExternMatchScript(self.read_extern_script.get_ImageMatch())
      self.tools_man.set_RunExternCopyObject( self.read_extern_script.get_CopyObject())
      self.tools_man.set_RunExternMouseMotion(self.read_extern_script.get_MouseMotion())
      self.tools_man.set_RunExternExport(     self.read_extern_script.get_Export())
      self.tools_man.set_RunExternRead(       self.read_extern_script.get_Read())
      self.tools_man.set_RunExternImageProcesingScript(self.read_extern_script.get_ImageProcessing())
      self.tools_man.set_ShowFrame(self.show_frame)
        

      self.notebook_frame.set_NotebookManager(self.notebook_man)

      self.notebook_man.set_DataDimension(self.dataset_dim)
      self.notebook_man.set_ToolsManager(self.tools_man)
      self.notebook_man.set_EditManager(self.edit_man)
      self.notebook_man.set_PathManager(self.path_man)
      self.notebook_man.set_LogManager(self.logg_man)
      self.notebook_man.set_SelectObjectManager(self.select_object_man)
      self.notebook_man.set_SelectFilenameManager(self.select_filename_man)

      self.notebook_man.set_EditFrame(self.edit_frame)
      self.notebook_man.set_DescriptionFrame(self.description_frame)
      self.notebook_man.set_RatingFrame(self.rating_frame)
      self.notebook_man.set_NotebookFrame(self.notebook_frame)
      self.notebook_man.set_ShowFrame(self.show_frame)

      self.show_frame.set_EditFrame(self.edit_frame)
      self.show_frame.set_EditManager(self.edit_man)
      self.show_frame.set_PathManager(self.path_man)
      self.show_frame.set_UserManager(self.user_man)
      self.show_frame.set_NotebookManager(self.notebook_man)
      self.show_frame.set_NotebookFrame(self.notebook_frame)
      self.show_frame.set_SelectObjectManager(self.select_object_man)
      self.show_frame.set_DescriptionFrame(self.description_frame)
      self.show_frame.set_RatingFrame(self.rating_frame)
      self.show_frame.set_SelectFilenameMan(self.select_filename_man)

   def run(self) :
      self.description_frame.run()
      self.select_filename_man.run()
      self.edit_frame.run()
      self.rating_frame.run()
      self.tools_frame.run()
      self.notebook_frame.run()

      self.select_object_man.run()
      self.notebook_man.run()

   def __save(self):
      self.notebook_man.save()
      self.path_man.save()
      self.resolution_man.save()
      self.object_man.save()

   def __back(self):
      self.notebook_man.back()

   def __forward(self):
      self.notebook_man.forward()

   def __refresh(self):
      self.notebook_man.refresh()


   def __on_key_press(self, event: object):
      print("MAIN key_press: event {}, state {}".format(event, event.state))
      command = self.key_press_man(event)
      print("MAIN cmd_key_press: command {}".format(command))
      # apply commnad
      #self.__do_cmd_key_press(command)

   def __do_cmd_key_press(self, command: str):
      print("MAIN cmd_key_press: command {}".format(command))
      if   (command == "s"):
         print("Ctrl + s pressed (Save event)")
         self.__save()
      elif (command == "z"):
         print("Ctrl + z pressed (Back event)")
         self.__back()
      elif (command == "y"):
         print("Ctrl + y pressed (Forward event)")
         self.__forward()
      elif (command == "r"):
         print("Ctrl + r pressed (Refresh event)")
         self.__refresh()
      else:
         pass

   # Display all
   def __display(self) :
      self.show_frame.show()
      # automaticaly show changes after 100 msec
      self.windows.after(100, self.__display)

   # Auto save
   def __auto_save(self) :
      self.__save()
      # automaticaly saving data after 5 min
      self.windows.after(300000, self.__auto_save)

   def __on_click(self, event):
      # Get the coordinates of the mouse click
      x, y = event.x_root, event.y_root
      print("outside tkinter widget mouse coord x {}, y {}".format(x, y))

   def __on_closing(self):
      print("++++++++++EXIT++++++++++")
      if messagebox.askokcancel("Exit", "Do you want to exit?"):
         #self.notebook_man.close()
         self.windows.destroy()

   def __init__(self, windows=None) :
      Frame.__init__(self, windows)
      self.windows   = windows

      self.filetypes = (("Type files", "*.png"), ("Type files", "*.jpg"), ("All files", "*.*"))
      self.key_press_man = KeyPressMan()
      """
      self.resolution_man = ResolutionManager(r"./", r"config_resolution.yaml", r"./config/config_resolution.yaml")
      self.path_man  = PathManager(r"./config/config_path_manager.yaml")
      self.user_man  = UserManager(self.path_man)
      print(self.path_man)
      self.dataset_dim  = WorkFrameDimension(r"./config/config_edit_frame_dim.yaml")
      self.notebook_man = NotebookManager(r"./config")
      self.frame_man    = FrameManager(windows)
      self.tools_man  = ToolsManager()
      self.edit_man   = EditManager()
      self.object_man = ObjectManager(self.path_man, self.user_man)
      self.change_user_name  = ChangeUserNameMenu(self.user_man, self.notebook_man)
      self.change_storage_format = ChangeStorageFormatMenu(self.path_man, self.notebook_man)
      self.run_detect_script = RunDetectScript(self.path_man, self.resolution_man, self.object_man, self.notebook_man, 
                                                 self.change_user_name, r"./config/config_run_script.yaml")
      self.select_object_man   = SelectObjectManager()
      self.select_filename_man = SelectFilenameManager()

      self.description_frame   = DescriptionFrame()
      self.edit_frame     = EditFrame()
      self.notebook_frame = NotebookFrame()
      self.rating_frame   = RatingFrame(self.notebook_man)
      self.tools_frame    = ToolsFrame(self.tools_man, self.notebook_man, self.path_man, self.edit_frame)
      self.show_frame     = ShowFrame()

      self.import_frame   = ImportFrame(windows, self.path_man, r"./config/default_rating.yaml")
      self.export_frame   = ExportFrame(windows, self.path_man, self.user_man)
      self.read_extern_script = ReadExternScript(self.path_man)

      self.logg_man       = LoggManager(r"./log")
      """

      #self.menubar_fn()
      #self.set_windows()
      #self.config()
      #self.run()
      # Bind the key press event to the windows root
      self.windows.bind("<KeyPress>", self.__on_key_press)
      # Bind the mouse click event to the root window
      self.windows.bind("<Button-1>", self.__on_click)
      #self.windows.after(100, self.__display)
      #self.windows.after(5000, self.__auto_save)
      self.windows.protocol("WM_DELETE_WINDOW", self.__on_closing)
      self.pack()


root = Tk()
root.title("Task manager")
print("geometry {}x{}".format(root.winfo_screenwidth(), root.winfo_screenheight()))
root.geometry("{}x{}".format(root.winfo_screenwidth(), root.winfo_screenheight()))
app = Application(root)
app.mainloop()
