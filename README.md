# Kong Gateway + PostgreSQL 設置指南

本 demo 專案主要示範如何使用 Kong 作為 API Gateway：代理外部測試 API（如 httpbin）以及本專案內自建的 Flask 範例 API（`simple-api`）。

## 服務架構

本配置包含以下服務：

1. **PostgreSQL** - Kong 的數據儲存
2. **Kong Gateway** - 主要的 API Gateway
3. **Kong Migrations** - 初始化 Kong 數據庫
4. **decK** - Kong CLI 管理工具（聲明式配置管理）

## 啟動服務

### 1. 啟動所有服務
```bash
docker-compose up -d
```

### 2. 檢查服務狀態
```bash
docker-compose ps
```


## 使用 decK 管理 Kong 配置

decK 是 Kong 官方提供的 CLI 工具，用於聲明式管理配置。


## 訪問地址

| 服務 | 地址 | 用途 |
|------|------|------|
| Kong Proxy | http://localhost:8000 | 代理 HTTP 請求 |
| Kong Admin API | http://localhost:8001 | 管理 API 配置 |
| Kong Admin HTTPS | https://localhost:8444 | 管理 API HTTPS |
| PostgreSQL | localhost:5432 | 數據庫 |

## 數據庫訪問

### 連接 PostgreSQL

```bash
docker exec -it kong-postgres psql -U kong -d kong
```

**預設認證資訊：**
- Username: `kong`
- Password: `kong_password`
- Database: `kong`

**也可以使用常見的DB IDE (ex: DBeaver)進行連線**


