import requests
url = "https://api.github.com/users/octocat"
response = requests.get(url)
print(response.status_code)
data=response.json()
print(f"GitHub用户名:{data["login"]}")
print(f"用户姓名：{data["name"]}")
print(f"公开仓库数量:{data["public_repos"]}")