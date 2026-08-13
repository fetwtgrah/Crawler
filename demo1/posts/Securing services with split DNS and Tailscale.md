# Securing services with split DNS and Tailscale

# 发布时间：Sat May 11 2024

Table of ContentsWhat is split DNS?Why is this useful?Implementing Split DNSSet up TailscaleSet up DNS with NextDNSRestrict access with Kubernetes IngressHelp!What is split DNS?Split DNS is a mechanism to route DNS records differently depending on the
network.It’s easier to explain this with an example.Given a domain,example.com, we can route it and all its subdomains to an IP
address:1.2.3.4.Performing a look up onfoobar.example.comwill return1.2.3.4:dig +short foobar.example.com1.2.3.4Performing the same look up via private DNS can return different results:dig +short foobar.example.com100.53.187.53Why is this useful?I use this for exposing services within myTailnetrather than the public
internet.This is useful for services that may have their own authentication, but where I
don’t trust the authentication mechanism(s), or where I’m not sharing the
service with any friends or family.Examples of services I host like this:GrafanaPrometheusThe LoungeImplementing Split DNSSet up TailscaleFollowTailscale’s excellent quick start
documentation.Next, install Tailscale on the machine you’ll be hosting private services on.At this point you should have:Tailscale installed on your development machineTailscale installed on the machine you’ll be using to expose private servicesTake note of your private machine's IP address, as we'll be setting DNS to
route to this IP in the next section.tailscale status100.101.100.10   hugos-mbp            username@      macOS   -100.53.187.53    private-machine      username@      linux   -└─┬─────────┘││└── Take note of this IP addressSet up DNS with NextDNSI have no interest in running my own DNS service, so I useNextDNSinstead.*(sidenote:Don’t worry, this isn’t a referral
link, I promise. I genuinely use this service, and find it useful for blocking
ads as well.)Once you’ve signed up, you’ll need to configure devices accessing private
services to use NextDNS.As we only want to route private services, we canprefix*(sidenote:This way we avoid having to add a new DNS route for each of our services.)our DNS record withinternal, e.g.*.internal.example.com.Including the*prefix routes all subdomains to the same route, e.g.abc.internal.example.comanddef.internal.example.comwill resolve to the
same IP address.Now you can add an internal rewrite in settings, routing*.internal.example.comto the Tailscale IP address of the private machine that
we noted down in the previous section:Now NextDNS should return the Tailscale IP address of your service:dig +short foobar.internal.example.com100.53.187.53If you’re running a webserver, that should also return a default response:curl foobar.internal.example.com<html><head><title>404 Not Found</title></head><body><center><h1>404 Not Found</h1></center><hr><center>nginx</center></body></html>Restrict access with Kubernetes IngressAs a bonus, if you’re running Kubernetes on your private machine, you can
restrict access toonly IP addresses within your Tailnet.Conveniently, all Tailscale IP addresses are in the100.xrange. You can restrict access by adding this annotation to your Ingress:apiVersion:networking.k8s.io/v1kind:Ingressmetadata:name:foobar-internalnamespace:foobarannotations:nginx.ingress.kubernetes.io/whitelist-source-range:"100.64.0.0/10"# ...Help!I’m aware I haven’t gone into great depth in this post, so feel free to contact
me if you have any trouble or questions.