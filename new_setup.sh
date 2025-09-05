
cd ~
git clone --reference=/opt/linux-stable.git https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable -b v6.6.17
git clone https://github.com/dgist-datalab/adv-sys-course
cd linux-stable
git am ../adv-sys-course/*.patch
make 24sys_defconfig -j
\time -v make bindeb-pkg -j64
cd ~
dpkg -i linux-headers-6.6.17+_6.6.17-00010-g6648e2dc3e94-1_amd64.deb
dpkg -i linux-image-6.6.17+_6.6.17-00010-g6648e2dc3e94-1_amd64.deb
reboot