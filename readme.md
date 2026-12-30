#  简介

此项目是集大家于一身的项目
实现功能:

1. 模拟共享网盘系统
2. 后端专用接口模拟
3. 文本加密签名验证
4. 集成自动化 DDNS 

## 运行

### 使用docker

1. docker-compose up -d
   
### 使用python

### 使用原生python运行

```bash
cd flask_s
python3 install -r ./requirements.txt
python3 app.py 0.0.0.0:80
```

#### 使用pdm (python虚拟环境管理运行)

```
cd flask_s
pdm update
pdm run start
```


## TODO

1. 考虑补充开放API文档
2. 加密解密功能也整个接口出来试试

## 私有配置

复制根目录的 `.env.example` 到同目录的 `.env`，仅在本机填写新值，限制文件权限。Docker Compose 会传入列出的变量。直接启动 Python 时，请用进程环境注入，应用不会自行加载 .env。请勿把真实值放入源码、测试或示例中。更改后需重新创建容器或重启相应进程才会生效。

- 支付使用 PAY_URL（HTTPS 网关根地址）、PAY_PID、PAY_KEY、SERVER_URL（回调站点根地址）。商户密钥只参与本地签名。
- 钉钉使用 DINGTALK_WEBHOOK 和 DINGTALK_SECRET，需要启用加签。
- 支付和消息服务优先读非空环境变量，兼容私有的 flask_s/y_data.yaml 同名字段。缺少配置时相应接口返回 503。
- SQL 数据库连接串使用 SQLALCHEMY_DATABASE_URI。
- 为多进程或持久化会话设置随机的 FLASK_SECRET_KEY，切换密钥后旧会话失效。
- MongoDB 通过 MONGODB_PWD 设置口令。邮件默认收件人通过 E_TO 设置，留空时使用发件账号。
