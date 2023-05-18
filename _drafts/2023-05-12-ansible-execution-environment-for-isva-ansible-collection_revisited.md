---
layout: post
title: "Ansible Execution Environment for the IBM ISVA Ansible collection revisited"
date: 2023-05-16 14:48:00 +0100
categories: ansible
tags: ansible tower isva isam ansible-galaxy ansible-navigator ee aap ansible-automation-platform awx ansible-builder
author: Tom Bosmans
---
So this is a follow-up to an earlier blog entry I wrote.

Ansible-runner is still a thing, but you should use ansible-navigator instead.

So the goal is to create a custom virtual environment (as a container image), make that image available (for instance on a public repository or on your local Automation hub instance) so it’s available to your developers and to Automation Platform (Tower).

# Ansible Builder

## Install ansible-builder

Install Ansible Builder, the tool to build a new execution environment. 
This example installs ansible-builder (and ansible) in a separate Python virtual environment (using a separate virtual environment is optional).

Note that you must have Python 3.8 or up, otherwise ansible-builder does not work.

``` bash
python3.9 -m pip install virtualenv
python3.9 -m virtualenv ~/venvansiblebuilder
source ~/venvansiblebuilder/bin/activate
pip install ansible-builder 

```

## Configure the image

Create a directory to contain your build information.

    mkdir ~/builder
    cd ~/builder

This directory needs to contain the configuration files for builder.
Most of these files are optional, but in the use case of preparing an
image for ISVA, only ansible.cfg is optional.

-   [execution-environment.yml](#execution-environmentyml)

-   [bindep.txt](#bindeptxt) : contains the operating system packages. The
    base image for ansible-runner is built on Cent OS

-   [requirements.txt](#requirementstxt-python) : contains
    the Python libraries

-   [requirements.yml](#_requirementsyml-galaxy) : contains
    the Ansible Galaxy configuration

-   [ansible.cfg](#ansiblecfg) : an ansible configuration file (optional)

### execution-environment.yml

This is the main configuration file. It contains the references to the
configuration files for Python, the system and Galaxy, and allows you to
include additional (Docker build) commands.

There's a newer version format here in comparison to the previous blog post (and I use different base images)

``` yaml
---
version: 2

images:
  base_image:
    name: quay.io/ansible/network-ee:latest
  builder_image:
    name: quay.io/ansible/ansible-builder:latest

dependencies:
  python: requirements.txt
  galaxy: requirements.yml
  system: bindep.txt

additional_build_steps:
  prepend:
    WORKDIR ~
    RUN pip3 install --upgrade pip setuptools
  append:
    RUN echo Successfully built the IBM ISAM Ansible Execution Environment with ibmsecurity 2023.4.26.0
```

The `images.base_image` (previously EE_BASE_IMAGE) is the base image to start from. The versions match
specific Ansible versions. You can find the available base ansible-runner images on quay.io:

<https://quay.io/repository/ansible/ansible-runner?tab=tags>

This is still true, but I've now based my image on `network-ee` .

A good starting point would also be `ghcr.io/ansible/creator-ee:v0.14.1` as a source, since this is the default that ansible-navigator is using.

### requirements.txt (Python)

The required Python libraries. You can define versions here if you need to (it’s a Python requirements file, after all)

---
> **NOTE**
If you have a running Python virtual environment for the IBM ISAM
Collection, you can start with `pip freeze > requirements.txt`.
---

The contents of the file:

```
requests
jmespath
PyYAML
python_ldap
ibmsecurity==2023.4.26.0
cryptography
python-dateutil
```

Custom Python libraries cannot be added here, because ansible builder does not support "Private repos". 
So if you want to add a custom Python repository (like test.pypi.org), we can add this in the `prepend` section of

`additional_build_steps`.

    RUN pip install --upgrade --index-url https://test.pypi.org/simple/ --no-deps tbosmans-isam-demo

### requirements.yml (Galaxy)

The required collections and roles, that will be downloaded from Ansible Galaxy (or from whatever you define in ansible.cfg). 
The configuration with a reference to the custom collection , looks like this:

``` yaml
---
collections:
  - community.general
  - ibm.isam
  - name: https://github.com/tombosmansibm/custom_isam_collection.git
    type: git
```

### bindep.txt (linux)

The required linux system packages. What’s in here will be passed to
`dnf` (the default package manager on Cent OS)

    # necessary for ibmsecurity:
    python38-devel
    openldap-devel
    gcc
    # support for git based repositories
    git

### ansible.cfg

The use of ansible.cfg is entirely optional, but you may need it if you have your own automation hub.
Note that this is not necessary if you just don't preinstall the collections...

``` properties
[galaxy]
#server_list = automation_hub, my_org_hub, release_galaxy
server_list = release_galaxy

[galaxy_server.automation_hub]
url=https://cloud.redhat.com/api/automation-hub/
auth_url=https://sso.redhat.com/auth/realms/redhat-external/protocol/openid-connect/token
token=my_ah_token

[galaxy_server.my_org_hub]
url=https://automation.my_org/
username=my_user
password=my_pass

[galaxy_server.release_galaxy]
url=https://galaxy.ansible.com/
```

## Build the image

Once you have prepared the configuration files, you can build the image.
You can immediately tag it (`-t`) and give it verbose output (`-v 3` , 2 is the default but is not very informative).

``` bash
ansible-builder build -v 3 -t ibm-isva-ee:0.0.5
```

### Problems during build

If you run into problems during build, it’s a good idea to pull in the latest base images from Quay.io.
Specifically the ansible-builder image needs to be refreshed manually, it will NOT automatically update.

``` bash
podman pull quay.io/ansible/ansible-builder:latest
```

And then try again.

## Push the image to a container registry. (optional step)

This step makes more sense if you use a local registry for your container images.

Login to the registry

    podman login quay.io

Tag the image (optional if you already tagged it during the build step)

    podman tag localhost/ibm-isva-ee:0.0.5 ibm-isva-ee:latest

Push to the registry. You need to replace my name with your own.

    podman push localhost/ibm-isva-ee:latest quay.io/tombosmansibm/ibm-isva-ee:latest

For quay.io, you’ll now have to make the image public using the web
interface unless you have at least a 'Developer' plan with them.

# Ansible Navigator

Now you can run playbooks using Ansible Navigator with the image you just
created yourself, or with the image I created earlier.

## Install Ansible Navigator locally

Install ansible runner on your host system, optionally in a virtual
environment

    pip install ansible-navigator

## Prepare file structure

There’s a structure that Ansible Navigator expects : you need a directory
containing your playbooks, with a directory named `inventory` to contain
your inventories.

**directory structure**

```
<playbook_dir>
├── ansible.cfg
├── ansible-navigator.yml
├── vault_password.sh
├── collections
│   └── requirements.yml
└── playbook.yml
```

## ansible-navigator.yml

This file is a yaml file that can contain some of the
commandline arguments as defaults.

This is an example, based on the image that I pushed to Quay.io earlier.

``` yaml
---
ansible-navigator:
  ansible:
    config:
      help: false
      path: ./ansible.cfg
    inventory:
      entries:
        - "~/ansible/isam_ansible_inventories/local"
  color:
    enable: true
    osc4: false
  app: run
  execution-environment:
    container-engine: podman
    enabled: true
    environment-variables:
      pass: []
    image: quay.io/tombosmansibm/ibm-isva-ee:latest
    pull:
      policy: tag
  mode: stdout
  time-zone: Europe/Brussels
```

## ansible.cfg

The ansible.cfg contains the `collections_path` parameter, to make sure the collections are loaded from the 
collections directory here.

```properties
[defaults]
gathering = explicit

no_target_syslog = True
################
# Reset role vars.  TODO: This should resolve a number of issues with the IBM ISAM Collection (TBC)
private_role_vars = true
#
############
collections_path = ./collections:~/.ansible/collections:/usr/share/ansible/collections

[inventory]
# If 'True' unparsed inventory sources become fatal errors, otherwise they are warnings.
unparsed_is_failed = True

[persistent_connection]
command_timeout = 180
```

# Install Collections locally

So we have installed a collection into the Execution environment, so this is strictly not necessary.

In ansible-navigator, the playbook directory is made available in the execution environment.
So by installing the collections into the `./collections` directory adjacent to the playbook directory,
it will be available in the container.

```bash
ansible-galaxy collection install -r collections/requirements.yml -p ./collections --force
```

Again, this is not strictly necessary, since we pre-installed the collection, but it allows you to use 
a different or newer version of the collection.

# Vault Passwords with ansible-navigator

Passing vault passwords to the Execution environment is a bit tricky.
Ansible Automation Platform does this automatically , so you don't have to worry about it there.
But in ansible-navigator, you need to make the password available to the EE container.

I use a slight variation from what's in the documentation <https://ansible-navigator.readthedocs.io/faq/#how-can-i-use-a-vault-password-with-ansible-navigator> 

Create a file `vault_password.sh` .   
Make it executable

vault_password.sh
```bash
#!/bin/sh
echo ${ANSIBLE_VAULT_PASSWORD}
```

Now when starting ansible-navigator, all environment variables that start with ANSIBLE_ are passed to the EE.
So before starting ansible-navigator, you need to store the vault password in the variable
`ANSIBLE_VAULT_PASSWORD`.

Make sure to prepend the `export` command with a space (` `), to keep it out of the command history !

```bash
 export ANSIBLE_VAULT_SECRET=my_password
```

Then you can start ansible-navigator and use `--vault-id` to link your vault with the bash script.

``` bash
ansible-navigator run playbook.yml -i myinventory --vault-id "VAULTID@vault_password.sh"
```

# Vaults in Ansible Automation Platform

Ansible Automation Platform, like Tower before it, does not support encrypted vault files in the inventory.
So then you have 2 options:
- use encrypted variables 
- put the vault files elsewhere

You can easily put the vaults in group_vars and/or host_vars directories adjacent to your playbook directory, like this:
I recommend to ONLY keep vaults in this directory structure, to avoid complicated variable precedence rules in Ansible.

```bash
├── ansible.cfg
├── ansible-navigator.yml
├── group_vars
│   └── all
│       └── vault.yml
├── host_vars
│   └── 172.16.73.131
│       └── vault.yml
├── collections
│   └── requirements.yml
└── playbook.yml
```

# Run playbooks with ansible-navigator

To run the 'playbook.yml' in the current directory on the execution
environment, you’d do this:
    
``` bash
ansible-navigator run playbook.yml
```

The inventory parameter (`-i`) is optional, because we included an inventory in our ansible-navigator.yml file.

## Run playbooks from the collection

You can also run playbooks from the ibm.isam collection, using a fqcn notation:

``` bash
ansible-navigator run ibm.isam.connectivity_check.yml -l 172.16.73.131
```

Note that this is not (yet) possible in Ansible Automation Platform !

# Debug your custom Execution environment

You can start a bash session in the Execution environment using the `exec` command :

    ansible-navigator exec

# Run playbooks in Ansible Automation Platform

As mentioned earlier, it's not possible to run playbooks directly from a collection in Ansible Automation Platform (because the UI demands a playbook in the configuration of a Task).

That playbook can import the playbook using `import_playbook`, with the fqcn (fully qualified collection name)

```yaml
---
- name: import playbook from collection
  import_playbook: ibm.isam.connectivity_check.yml
```

## Ansible Automation Platform preparation

To run the playbooks on Ansible Automation Platform, we need to define a number of components:

- [Credentials](#Credentials)
- [Execution environment](#Execution environment)
- [Project](#Project)
- [Inventory](#Inventory)
- [Task](#Task)

### Credentials

There's various credentials required to run this
- SCM credential : the credential to use to pull the information from GitHub.
- Vault credential : the password for the vaults

#### SCM Credential

In this case, I've generated a new SSH key, and placed the private key in this SCM credential.
The public key is added in Github as a deploy key in this case.

![Image:SCM](/assets/img/isva_ee/aap_git_credential_edit.png)

### Execution environment

The EE can be downloaded from Quay.io.  Note that there's no need for a credential here, since the resource is marked `public` in Quay.io.

This is the same Execution Environment we use to run ansible-navigator and it's the EE I published earlier.

![Image:AAP Execution environment](/assets/img/isva_ee/aap_execution_environment.png)

### Project

The Project 

![Image:Project](/assets/img/isva_ee/aap_project.png)

In this case, we have the inventory as part of the Project.

### Inventory

Create a new inventory.

![Image:Inventory](/assets/img/isva_ee/aap_inventory.png)

After initially saving the inventory, the `Sources` tab becomes available.

![Image:Saved inventory](/assets/img/isva_ee/aap_inventory_aftersave.png)

Now we can add a Source, where we can select "Sourced from a Project".
Select the Project we created earlier (because that includes the inventory as well).

![Image:Saved inventory](/assets/img/isva_ee/aap_inventory_source.png)

Obviously you could split this into 2 separate projects : a Project with the Playbooks and a Project that contains your inventories.

### Task

