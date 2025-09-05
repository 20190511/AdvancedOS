cd linux-stable
git am ../adv-sys-course/*.patch
make 24sys_defconfig -j
\time -v make bindeb-pkg -j64