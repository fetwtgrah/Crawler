import  requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import re
from markdownify import markdownify
headers={
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0"
}

r=requests.get("https://hugo.md/post/?utm_source=chatgpt.com",headers=headers)
soup=BeautifulSoup(r.text,"html.parser")
# print(r.status_code)
urls=[]
titles=[]
basic_url="https://hugo.md/"
for context_title in soup.find_all("a",attrs={"class":"title"}):
     titles.append(context_title.get_text(strip=True))
     urls.append(urljoin(basic_url,context_title.get("href")))
#针对对应的url提取文章
os.makedirs("demo1/posts", exist_ok=True)
for url in urls:
     r=requests.get(url,headers=headers)
     soup=BeautifulSoup(r.text,"html.parser")
     time=soup.find("span",attrs={"class":"post-date"}).get_text(strip=True)
     post=soup.find("div",attrs={"class":"post-content"})
     post_md=markdownify(str(post))#渲染md文档
     title=soup.find("h1",attrs={"class":"post-title"}).get_text(strip=True)
     safe_title = re.sub(r'[\\/:*?"<>|]', '', title)
     with open(f"demo1/posts/{safe_title}.md","w",encoding="utf-8") as f:
            f.write(f"# {title}\n\n")
            f.write(f"# 发布时间：{time}\n\n")
            f.write(post_md)

