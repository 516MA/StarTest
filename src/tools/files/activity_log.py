import os
from datetime import datetime
from src.tools.config_manager import settings as global_config
from pathlib import Path

# @class ActivityLog
# @description Singleton to manage execution logs with cumulative depth levels.
class ActivityLog:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ActivityLog, cls).__new__(cls)
            cls._instance._file = None
            cls._instance._folder = "log"
            cls._instance._is_open = False
            cls._instance._msg_indent = 1
            
            # Load LOG_LEVEL from config, default to 1 if not specified
            try:
                cls._instance._log_level = int( global_config.get().LOG_LEVEL )
            except:
                cls._instance._log_level = 1
                
        return cls._instance

    def __init__(self):
        # The constructor handles instance persistence via Singleton
        self._is_open = False
        self._log_level = 0
        self._msg_indent = 1

    @staticmethod
    def load_log_level():
        res = 7
        try:
            res = int( global_config.get().LOG_LEVEL )
        except:
            res = 9
        return res
    # @method set_folder
    # @description Changes the destination folder for logs.
    def set_folder(self, path) -> None:
        self._folder = path

    # @method delete_file_safely
    # @description It detlete a file if it exists, but return false if the file not exists 
    #               or it is not possible delte the file.
    # @param file_path str It is the path fo the file.
    # @return bool It is true if the file has been delete without problems.
    @staticmethod
    def delete_file_safely(file_path) -> bool :
        file = Path(file_path)
        if file.exists() and file.is_file():
            file.unlink()
            return True
        return False
    
    # @method open
    # @description Creates and opens the log file if LOG_LEVEL > 0.
    def open(self, test_name="Execution") -> None:
        self._log_level = ActivityLog.load_log_level()
        # Level 0 disables everything
        if ((self._log_level < 1) or self._is_open):
            return
        try:
            abs_log_path = os.path.abspath(self._folder)
            if not os.path.exists(abs_log_path):
                os.makedirs(abs_log_path)

            timestamp = datetime.now().strftime("%Y%m%d")
            #filename = f"{test_name}_{timestamp}.log"  # filename qith time stamp
            filename = f"{test_name}.log"
            filename = "".join([c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')]).strip()
            filepath = os.path.join( abs_log_path, filename )

            ActivityLog.delete_file_safely( filepath )
            self._file = open( filepath, "a", encoding="utf-8" )
            self._is_open = True
            self.title(f"STARTING TEST CASE: {test_name}")
        except Exception as e:
            print(f"--- ERROR CREATING LOG FILE: {str(e)} ---")

    # @method close
    # @description Safely closes the log file.
    def close(self) -> None:
        if self._is_open and self._file:
            self.title("END OF EXECUTION")
            self._file.close()
            self._file = None
            self._is_open = False

    def _write_line(self, msg, indent=1, prefix="", required_level=1) -> None:
        if not self._is_open or self._log_level < required_level:
            return
        
        self._msg_indent = indent + 1
        now = datetime.now().strftime("%Y/%m/%d %H:%M:%S.%f")[:-3]
        tabs = " " * (indent * 4)
        pref = f"{prefix}: " if prefix else ""
        
        try:
            self._file.write(f"{now}: {tabs}{pref}{msg}\n")
            self._file.flush()
        except:
            pass

    # --- Level 1: Core (Titles, Errors, Steps) ---
    def title(self, msg):
        if (not self._is_open) or (self._log_level < 1): return
        
        now = datetime.now().strftime("%Y/%m/%d %H:%M:%S.%f")[:-3]
        line = "=" * 20
        self._file.write(f"{now}: {line} {msg} {line}\n")
        self._file.flush()

    def step(self, msg): self._write_line(msg, 1, "STEP", 1)
    def error(self, msg): self._write_line(msg, 1, "ERROR", 1)
    def write(self, msg): self._write_line(msg, 1, "", 1)

    # --- Level 2: Actions & Outcomes ---
    def action(self, msg): self._write_line(msg, 2, "ACTION", 2) # Per your previous structure
    def warning(self, msg): self._write_line(msg, 1, "WARNING", 2)
    def pass_msg(self, msg): self._write_line(msg, 1, "PASS", 2)
    def fail(self, msg): self._write_line(msg, 1, "FAIL", 2)

    # --- Level 3: Logic (Skills & Info) ---
    def task(self, msg): self._write_line(msg, 3, "TASK", 3)
    def skill(self, msg): self._write_line(msg, 4, "SKILL", 3)
    def info(self, msg): self._write_line(msg, 1, "INFO", 3)

    # --- Level 4: Technical (Interactions) ---
    def interaction(self, msg): self._write_line(msg, 5, "INTER", 4)

    # --- Level 5: Detailed (Messages) ---
    def msg(self, msg): 
        self._write_line(msg, self._msg_indent, "", 5)
        self._msg_indent = self._msg_indent - 1

# Global Constant Instance
logger = ActivityLog()