---
cloud-user
  1  top -c
    2  exit
    3  ifconfig
    4  ip
    5  ip addr
    6  curl https://www.tijd.be
    7  clear
    8  exit
    9  sudo dnf install --enablerepo=ansible-automation-platform-2.2-for-rhel-9-x86_64-rpms ansible-automation-platform-installer
   10  subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   11  passwd
   12  subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   13  sudo subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   14  subscription-manager register
   15  sudo subscription-manager register
   16  subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   17  sudo subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   18  sudo subscription-manager attach --pool-id=2c94a72f8650d31f01866fc49f995d73
   19  sudo subscription-manager attach --pool=2c94a72f8650d31f01866fc49f995d73
   20  sudo subscription-manager list --consumed
   21  sudo subscription-manager repos --enable ansible-automation-platform-2.2-for-rhel-9-x86_64-rpms
   22  cd /opt/
   23  ls
   24  sudo dnf search ansible-automation-platform
   25  sudo subscription-manager repos --enable ansible-automation-platform-2.3-for-rhel-9-x86_64-rpms
   26  sudo dnf search ansible-automation-platform
   27  sudo subscription-manager repos --enable ansible-automation-platform-2.4-for-rhel-9-x86_64-rpms
   28  sudo dnf search ansible-automation-platform
   29  sudo dnf update
   30  subscription-manager register --auto-attach
   31  sudo subscription-manager register --auto-attach
   32  sudo subscription-manager refresh
   33  sudo dnf update
   34  sudo subscription-manager list --available --all
   35  date
   36  sudo systemctl disable chronyd
   37  sudo ntpdate
   38  sudo 
   39  sudo timedatectl
   40  sudo timedatectl --help
   41  sudo timedatectl set-ntp 1
   42  sudo timedatectl timesync-status
   43  sudo systemctl enable chronyd
   44  sudo timedatectl timesync-status
   45  sudo timedatectl set-tie
   46  sudo timedatectl set-time
   47  sudo timedatectl set-time --help
   48  sudo timedatectl set-time Mon 2023-05-15 19:44:31
   49  sudo timedatectl set-time '2023-05-15 19:44:31'
   50  sudo timedatectl set-ntp 0
   51  sudo timedatectl set-time '2023-05-15 19:44:31'
   52  sudo timedatectl
   53  sudo timedatectl set-time-zone Europe/Brussels
   54  sudo timedatectl
   55  sudo timedatectl set-time '2023-05-15 19:45:00'
   56  sudo timedatectl
   57  sudo dnf update
   58  sudo dnf install --enablerepo=ansible-automation-platform-2.2-for-rhel-9-x86_64-rpms ansible-automation-platform-installer
   59  sudo dnf install --enablerepo=ansible-automation-platform-2.3-for-rhel-9-x86_64-rpms ansible-automation-platform-installer
   60  sudo dnf install ansible-core
   61  sudo dnf search python3
   62  cd /tmp
   63  curl https://access.cdn.redhat.com/content/origin/files/sha256/74/7456b98f2f50e0e1d4c93fb4e375fe8a9174f397a5b1c0950915224f7f020ec4/ansible-automation-platform-setup-bundle-2.3-2.1.tar.gz?user=6c37714a6d2399555793ebb6d67ff035&_auth_=1684194515_abd0882366ddfe386b12d0ce08bed129
   64  ls
   65  wget https://access.cdn.redhat.com/content/origin/files/sha256/74/7456b98f2f50e0e1d4c93fb4e375fe8a9174f397a5b1c0950915224f7f020ec4/ansible-automation-platform-setup-bundle-2.3-2.1.tar.gz?user=6c37714a6d2399555793ebb6d67ff035&_auth_=1684194515_abd0882366ddfe386b12d0ce08bed129
   66  curl -O https://access.cdn.redhat.com/content/origin/files/sha256/74/7456b98f2f50e0e1d4c93fb4e375fe8a9174f397a5b1c0950915224f7f020ec4/ansible-automation-platform-setup-bundle-2.3-2.1.tar.gz?user=6c37714a6d2399555793ebb6d67ff035&_auth_=1684194515_abd0882366ddfe386b12d0ce08bed129
   67  cd /
   68  ls
   69  cd /home/cloud-user/
   70  ls
   71  mkdir software
   72  exit
   73  cd software/
   74  ls
   75  tar xvzf ansible-automation-platform-setup-2.3-2.tar.gz 
   76  ls
   77  cd ansible-automation-platform-setup-2.3-2
   78  ls
   79  vi inventory 
   80  cat setup.sh 
   81  :q
   82* 
   83  vi inventory
   84  sudo -i
   85* 
   86  sudo subscription-manager --help
   87  sudo subscription-manager remove
   88  sudo subscription-manager remove --all
   89  sudo subscription-manager list --available --all
   90  sudo subscription-manager unregister
   91  sudo subscription-manager register
   92  sudo subscription-manager list --available --all
   93  history | grep -B4 -A4 pool
   94  sudo subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
   95  sudo dnf install --enablerepo=ansible-automation-platform-2.3-for-rhel-9-x86_64-rpms ansible-automation-platform-installer
   96  sudo dnf install --enablerepo=ansible-automation-platform-2.3-for-rhel-8-x86_64-rpms ansible-automation-platform-installer
   97  subsciption-manager list
   98  sudo subsciption-manager list
   99  sudo subscription-manager list
  100  subscription-manager list --consumed
  101  sudo subscription-manager list --consumed
  102  sudo subscription-manager attach --help
  103  sudo subscription-manager list --available --all | grep "Ansible Automation Platform" -B 3 -A 6
  104  sudo subscription-manager list --available --all
  105  sudo subscription-manager register --auto-attach
  106  sudo subscription-manager attach --pool=2c946bc9870f5b0a018714490da54958
  107  cd software/ansible-automation-platform-setup-2.3-2
  108  ls
  109  ./setup.sh 
  110  sudo -i
  111  sudo dnf install --enablerepo=ansible-automation-platform-2.3-for-rhel-8-x86_64-rpms ansible-automation-platform-installer
  112  sudo dnf update
  113  cd /etc/yum.repos.d/
  114  ls
  115  vi redhat.repo 
  116  cd /etc/yum/repos.d
  117  sudo ubscription-manager repos --list
  118  sudo subscription-manager repos --list
  119* 
  120  sudo subscription-manager list --available --all
  121  sudo subscription-manager attach --pool=2c94b376870f5b140187143a420b4f69
  122  sudo -i
  123  history

root
    1  pwd
    2  cd /home/cloud-user/software/ansible-automation-platform-setup-2.3-2
    3  ls
    4  ./setup.sh -h
    5  ./setup.sh
    6  pip install ansible
    7  python -m pip install pip
    8  python3 -m pip install pip
    9  python3 -m ensurepip --upgrade
   10  python3 -m pip3 install ansible
   11  python3 -m pip install ansible
   12  ./setup.sh
   13  export PATH=$PATH:/usr/local/bin
   14  ./setup.sh
   15  cat ./setup.log
   16  vi inventory
   17  shutdown -h now
   18  cd /home/cloud-user/software/ansible-automation-platform-setup-2.3-2
   19  ./setup.sh 
   20  exit
   21  cd /home/cloud-user/software/ansible-automation-platform-setup-2.3-2
   22  ./setup.sh 
   23  subscription-manager register
   24  subscription-manager register --help
   25  subscription-manager register --auto-attach --force
   26  exit
   27  cd /home/cloud-user/software/ansible-automation-platform-setup-2.3-2
   28  ./setup.sh
   29  subscription-manager --help
   30  subscription-manager attach --help
   31  subscription-manager register --help
   32  subscription-manager register --activationkey tomstower_activation1
   33  subscription-manager register --activationkey tomstower_activation1 --force
   34  subscription-manager register --activationkey tomstower_activation1 --force --org 16110651
   35  ./setup.sh
   36  cd /etc/yum.repos.d/
   37  ls
   38  vi redhat.repo 
   39  yum repolist
   40  subscription-manager repos --list
   41  insights-client --register
   42  subscription-manager repos --list
   43  insights-client --unregister
