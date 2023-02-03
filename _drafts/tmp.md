---
# Mockoon

## cli

Get the container:

    podman pull docker.io/mockoon/cli




## ui interface

Windows:

    choco install mockoon

# Linux server

On a linux server, we can run the services that we've developed locally.

    podman run --replace --name mockoon-service -d -v ./mockoon-service.json:/data -p 3001:3001 mockoon/cli:latest -d data -p 3001

This doesn't work, so we need to prepare an selinux policy

## Udica

https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_selinux/creating-selinux-policies-for-containers_using-selinux#introduction-to-udica_creating-selinux-policies-for-containers

Install udica

     sudo yum install -y udica

Start the container without selinux:

    podman run -d --replace --name mockoon-service -v ./mockoon-service.json:/data:ro --security-opt="label:disable" -p 3001:3001 mockoon/cli:latest -d data -p 3001

Get the container name, check it's running

    podman ps

Generate the container configuration:

    podman inspect mockoon-service > mockoon-container.json

Run udica:

    sudo udica -j mockoon-container.json mockoon-service

This creates this output:

```bash
Policy mockoon-service created!

Please load these modules using:
# semodule -i mockoon-service.cil /usr/share/udica/templates/{base_container.cil,net_container.cil}

Restart the container with: "--security-opt label=type:mockoon-service.process" parameter
```

Perform what udica suggest:

    sudo semodule -i mockoon-service.cil /usr/share/udica/templates/{base_container.cil,net_container.cil}

Now run with `--security-opt label=type:mockoon-service.process`

    podman run -d --replace --name mockoon-service -v ./mockoon-service.json:/data:ro --security-opt label=type:mockoon-service.process -p 3001:3001 mockoon/cli:latest -d data -p 3001


The `mockoon-service.cil` file can be deployed on other systems , for root-less podman:
TODO: I'm not sure what else you need, tbh.  You may need udica on those systems as well.

mockoon-service.cli:
```bash
(block mockoon-service
   (blockinherit container)
   (blockinherit restricted_net_container)
   (allow process ntop_port_t ( tcp_socket (  name_bind )))
   (allow process user_home_t ( dir ( getattr ioctl lock open read search )))
   (allow process user_home_t ( file ( getattr ioctl lock open read )))
   (allow process user_home_t ( fifo_file ( getattr open read lock ioctl )))
   (allow process user_home_t ( sock_file ( getattr open read )))
)
```


# WebSEAL setup

junction /mockoon (transparent path)
 - met header IV-USER

## Diensten als POP

| POP                                       | Test url                                                                           |
|-------------------------------------------|------------------------------------------------------------------------------------|
| DienstInkomstenbelastingBelastingjaar2013 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2013 |
| DienstInkomstenbelastingBelastingjaar2014 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2014 |
| DienstInkomstenbelastingBelastingjaar2015 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2015 |
| DienstInkomstenbelastingBelastingjaar2016 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2016 |
| DienstInkomstenbelastingBelastingjaar2017 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2017 |
| DienstInkomstenbelastingBelastingjaar2018 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2018 |
| DienstInkomstenbelastingBelastingjaar2019 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2019 |
| DienstInkomstenbelastingBelastingjaar2020 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2020 |
| DienstInkomstenbelastingBelastingjaar2021 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2021 |
| DienstInkomstenbelastingBelastingjaar2022 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2022 |
| DienstInkomstenbelastingBelastingjaar2023 | https://ontisam.ont.belastingdienst.nl/mockoon/InkomstenbelastingBelastingjaar2023 |
| DienstVerklaringgeenprivegebruikauto      | https://ontisam.ont.belastingdienst.nl/mockoon/Verklaringgeenprivegebruikauto      |
| DienstSchenkbelasting                     | https://ontisam.ont.belastingdienst.nl/mockoon/Schenkbelasting                     |
| DienstMijntoeslagen                       | https://ontisam.ont.belastingdienst.nl/mockoon/Mijntoeslagen                       |
| DienstBankrekeningnummersOndernemer       | https://ontisam.ont.belastingdienst.nl/mockoon/BankrekeningnummersOndernemer       |
| DienstBeheerContactgegevens               | https://ontisam.ont.belastingdienst.nl/mockoon/BeheerContactgegevens               |
| DienstLoonheffingen                       | https://ontisam.ont.belastingdienst.nl/mockoon/Loonheffingen                       |
| DienstOmzetbelasting                      | https://ontisam.ont.belastingdienst.nl/mockoon/Omzetbelasting                      |
| DienstVerhuurderheffing                   | https://ontisam.ont.belastingdienst.nl/mockoon/Verhuurderheffing                   |
| DienstGeldZaken                           | https://ontisam.ont.belastingdienst.nl/mockoon/GeldZaken                           |
| DienstIntermediate                        | https://ontisam.ont.belastingdienst.nl/mockoon/Intermediate                        |
