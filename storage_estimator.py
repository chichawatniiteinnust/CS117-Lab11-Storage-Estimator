student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("How many backup copies do you want?: "))
 
#calculating total file size in megabyte
total_mb = file_count * average_size_mb
#calculating total file size in gigabytes
total_gb = total_mb / 1024
#calculating total file size in megabiots
total_megabits = total_mb * 9
#calculating total file transfer time in seconds
transfer_seconds = total_megabits / upload_speed_mbps
#calculating total file transfer time in minutes
transfer_minutes = transfer_seconds / 60
#storage required by backups 
backup_storage_mb = number_of_backup_copies*total_mb
backup_storage_gb = backup_storage_mb /1024
 
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Total storage required by backups(MB):", backup_storage_mb)
print("Total storage required by backups(GB):", backup_storage_gb)
combined_total_gb = total_gb + backup_storage_gb
print("Combined total storage including backups (GB):", combined_total_gb)