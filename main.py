class LogStatsAnalyzer:
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file

    def read_logs(self):
        try:
            with open(self.input_file, 'r') as f:
                lines = f.readlines()
                return lines
        except FileNotFoundError:
            print("File not found!")
            return []

    def analyze(self, lines):
        error_lines = sum(1 for line in lines if ("ERROR" in line))
        warning_lines = sum(1 for line in lines if ("WARNING" in line) )
        info_lines = sum(1 for line in lines if("INFO" in line) )
        total_lines = sum(1 for line in lines )
        return {
    "error_lines": error_lines,
    "warning_lines": warning_lines,
    "info_lines": info_lines,
    "total_lines": total_lines
}       

    def save_report(self, stats):
        try:
            with open(self.output_file,'w') as file:
                file.write(f"error_lines : {stats['error_lines']}\n")
                file.write(f"warning_lines : {stats['warning_lines']}\n")
                file.write(f"info_lines : {stats['info_lines']}\n")
                file.write(f"total_lines : {stats['total_lines']}\n")
            print("Report Saved Successfully. You can check the file. \n")
        except FileNotFoundError:
            print("File not Found. Check again.\n")
        except Exception as e:
            print(f"Error : {e} . Check again.") 
   
analyzer = LogStatsAnalyzer("server_stats.log", "log_stats_report.txt")

lines = analyzer.read_logs()
stats = analyzer.analyze(lines)
analyzer.save_report(stats)
