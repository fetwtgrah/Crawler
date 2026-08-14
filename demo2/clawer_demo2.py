import  requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import re
from markdownify import markdownify
headers={
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0"
}
r=requests.get("https://deepseek-harness.github.io/deepseek-harness/develop/basic/")
s=BeautifulSoup(r.text,"html.parser")
post=s.find("div",attrs={"class":"vp-doc _deepseek-harness_develop_basic_"})
md=markdownify(str(post))
with open("demo2/post1.md","w",encoding="utf-8") as f:
    f.write(md)
print("finish")