import os
import subprocess

home = os.getenv("HOME")
linux_dir = os.path.join(home, "linux-stable")

def run_and_print(cmd, cwd=None):
    process = subprocess.Popen(
        cmd, cwd=cwd, shell=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, bufsize=1
    )
    for line in process.stdout:
        print(line, end="")   # 이미 개행 포함되어 있음
    process.wait()
    return process.returncode

def build():
    os.chdir(linux_dir)
    print(f">> pwd: {os.getcwd()}")
    
    print("make 24sys_defconfig -j")
    os.system("make 24sys_defconfig -j")

    print("\\time -v make bindeb-pkg -j64")
    exit_code = run_and_print("\\time -v make bindeb-pkg -j64", cwd=linux_dir)
    print(f">> Exit code : {exit_code}")
    if exit_code != 0:
        print(">> Your Code is Error!")
        exit(1)

def grep_files():
    flists = os.listdir(home)
    headers = []
    images = []

    latest_id = -1
    for file in flists:
        if "linux-headers-6.6.17+_6.6.17" in file:
            headers.append(file)
        if "linux-image-6.6.17+_6.6.17" in file and not "dbg" in file:
            images.append(file)
    for header in headers:
        latest_id = max(latest_id, int(header.rsplit("-", maxsplit=1)[-1].replace("_amd64.deb", "")))
    
    new_header = ""
    new_image = ""
    for header in headers:
        if f"-{latest_id}_amd64.deb" in header:
            new_header = header
    for image in images:
        if f"-{latest_id}_amd64.deb" in image:
            new_image = image

    print(f" >> {new_header}")
    print(f" >> {new_image}")
    
    os.chdir(home)
    lines = [
        f"dpkg -i {new_header}",
        f"dpkg -i {new_image}"
    ]
    for line in lines:
        print(line)
        os.system(line)

    print("REBOOT")
    os.system("reboot")

if __name__ =="__main__":
    build()
    grep_files()