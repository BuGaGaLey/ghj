import os
import time

source = [r'C:\Code']

target_dir = r'C:\Code'

target = target_dir + os.sep + time.strftime('%Y%m%d%H%M%S') + '.zip'

if not os.path.exists(target_dir):
    os.mkdir(target_dir)

zip_command = r'""C:\Program Files\GnuWin32\bin\zip.exe" -r {0} {1}"'.format(target, ' '.join(source))

print('Zip command is:')
print(zip_command)
print('Running:')
if os.system(zip_command) == 0:
    print('\nSuccessful backup to', target)
else:
    print('\nBackup FAILED')


