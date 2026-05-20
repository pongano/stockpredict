# Stock Forecast Web Project Plan

เอกสารนี้สรุปทั้ง `project plan` และ `task list` สำหรับโปรเจกต์เว็บพยากรณ์ราคาหุ้น โดยอิงจากแนวทางเริ่มต้นแบบ `greenfield project`

## 1. Project Overview

### Goal
- สร้างเว็บสำหรับค้นหาหุ้น ดูข้อมูลราคาอดีต และแสดงผลพยากรณ์ราคาหุ้นระยะสั้น
- ช่วยให้ผู้ใช้เห็นทั้งแนวโน้มราคาและตัวชี้วัดความแม่นยำของโมเดล

### Target Users
- นักลงทุนรายย่อย
- ผู้ใช้งานที่ต้องการทดลองดูแนวโน้มจากโมเดล
- ผู้พัฒนาที่ต้องการต่อยอดระบบ forecast

### MVP Scope
- ค้นหาสัญลักษณ์หุ้น
- แสดง historical price chart
- แสดง forecast 7-30 วัน
- แสดงผล backtest หรือ model metrics
- มี disclaimer ว่าไม่ใช่คำแนะนำการลงทุน

## 2. Suggested Architecture

### Frontend
- `Next.js`
- `TypeScript`
- Chart library เช่น `Recharts` หรือ `ECharts`

### Backend
- `FastAPI` หรือ `NestJS`
- REST API สำหรับหุ้น, ราคา, forecast, metrics

### ML Layer
- Python service สำหรับ training และ inference
- baseline model เริ่มจากแบบง่ายก่อน เช่น Moving Average, Prophet หรือ LSTM

### Data Layer
- `PostgreSQL` สำหรับเก็บข้อมูลหุ้น ราคา forecast และ metrics
- `Redis` สำหรับ caching และ background jobs ถ้าจำเป็น

### Data Source
- `Yahoo Finance`
- `Alpha Vantage`
- หรือ provider อื่นที่ทีมเลือก

### Deployment
- Frontend: `Vercel`
- API / ML: `Railway`, `Render`, `Docker`, หรือ `AWS`

## 3. Core Modules

### `market-data`
- ดึงข้อมูล historical price
- normalize format ของข้อมูล
- จัดการ adjusted close, missing values, timestamps
- อัปเดตราคาประจำวัน

### `forecast-engine`
- train model
- run inference
- ทำ backtest
- เก็บ model metrics เช่น `MAE`, `RMSE`, `MAPE`
- versioning โมเดล

### `api-layer`
- endpoint ค้นหาหุ้น
- endpoint historical prices
- endpoint forecast
- endpoint metrics

### `web-app`
- dashboard
- stock detail page
- historical chart
- forecast chart overlay
- summary cards
- loading / empty / error states

### `admin/internal`
- trigger retraining
- monitor data freshness
- inspect model performance

## 4. Development Phases

### Phase 1: Setup
- สร้าง repository
- เลือกโครงสร้างโปรเจกต์ เช่น `web/`, `api/`, `ml/`, `docs/`
- ตั้งค่า lint, format, TypeScript, env files
- ตั้งค่า CI เบื้องต้น

### Phase 2: Data Pipeline
- เลือกแหล่งข้อมูลหุ้น
- ดึงและบันทึก historical prices
- ออกแบบ schema สำหรับข้อมูลหุ้นและราคา
- ทำ scheduled job สำหรับอัปเดตรายวัน

### Phase 3: Baseline Forecast
- เลือก baseline model
- สร้าง pipeline สำหรับ train/inference
- ทำ backtest
- เก็บ metrics ลง database

### Phase 4: Web MVP
- สร้าง dashboard
- สร้าง stock detail page
- เชื่อม chart กับ API
- แสดง forecast พร้อม summary

### Phase 5: Production Hardening
- เพิ่ม validation
- เพิ่ม caching
- เพิ่ม monitoring/logging
- เพิ่ม test coverage
- เพิ่ม disclaimer และ risk communication

### Phase 6: Advanced Features
- watchlist
- alerts
- technical indicators
- sentiment analysis
- multi-model ensemble

## 5. Suggested 6-Week Roadmap

### Week 1
- สรุป requirement
- เลือก tech stack
- setup repo และ CI

### Week 2
- ออกแบบ database schema
- เชื่อม data source
- เริ่ม data ingestion

### Week 3
- สร้าง baseline model
- ทำ train/backtest flow
- เก็บ evaluation metrics

### Week 4
- พัฒนา backend API
- เปิด endpoint historical prices และ forecast
- เริ่มเชื่อม frontend

### Week 5
- พัฒนา dashboard และ stock detail page
- เพิ่ม charts และ forecast summary
- จัดการ loading/error states

### Week 6
- ทดสอบ end-to-end
- deploy staging/production
- เขียนเอกสารและตรวจความพร้อมก่อนใช้งานจริง

## 6. Feature Backlog

### P0
- ค้นหาหุ้น
- historical chart
- forecast chart
- model metrics
- disclaimer

### P1
- watchlist
- price alerts
- เปรียบเทียบหลายหุ้น

### P2
- login
- portfolio simulation
- news sentiment
- advanced ensemble models

## 7. Non-Functional Requirements

- API response time สำหรับหน้าหลักควรอยู่ราว `1-2s`
- ข้อมูลราคาต้องมี timestamp ชัดเจน
- training และ inference ควรถูกแยกความรับผิดชอบ
- ระบบต้องมี logging และ retry สำหรับ data ingestion
- ต้องมี disclaimer เพื่อป้องกันการตีความเป็นคำแนะนำการลงทุน

## 8. Risks

- ข้อมูลจาก provider อาจไม่สม่ำเสมอ
- โมเดลอาจแม่นในอดีตแต่ไม่แม่นในตลาดจริง
- ผู้ใช้อาจตีความ forecast เป็นคำแนะนำลงทุน
- ค่าใช้จ่ายของ data/API อาจเพิ่มขึ้นตามปริมาณการใช้งาน

## 9. Task List

### 9.1 Project Setup
- สร้าง `git repository`
- กำหนดโครงสร้างโปรเจกต์ เช่น `web/`, `api/`, `ml/`, `docs/`
- ตั้งค่า `.editorconfig`, `.gitignore`, `README.md`
- ตั้งค่า `ESLint`, `Prettier`, `TypeScript`
- ตั้งค่า `.env.example`
- ตั้ง CI เบื้องต้นสำหรับ lint และ build

### 9.2 Product Definition
- ระบุ user flow หลักของ MVP
- สรุป feature รอบแรก
- กำหนดช่วง forecast เช่น `7`, `14`, `30` วัน
- เขียน requirement เรื่อง disclaimer
- กำหนด success metrics

### 9.3 System Design
- เลือก tech stack
- ออกแบบ architecture ระดับสูง
- กำหนดการเชื่อมต่อระหว่าง `web`, `api`, `ml`
- ออกแบบ database schema
- กำหนด strategy สำหรับ background jobs และ retraining

### 9.4 Market Data Pipeline
- เลือก data source หลัก
- สร้าง service ดึง historical price
- จัดการ date format, adjusted close, missing values
- บันทึกข้อมูลลง database
- สร้าง scheduled job สำหรับอัปเดตรายวัน
- เพิ่ม logging และ retry

### 9.5 ML Baseline
- เลือก baseline model ตัวแรก
- สร้าง pipeline สำหรับ train/inference
- สร้าง train job หรือ script
- สร้าง backtest flow
- เก็บ metrics เช่น `MAE`, `RMSE`, `MAPE`
- ออกแบบ model versioning และ forecast storage

### 9.6 Backend API
- สร้าง API project
- ทำ endpoint ค้นหาหุ้น
- ทำ endpoint historical prices
- ทำ endpoint forecast
- ทำ endpoint model metrics
- เพิ่ม validation และ error handling
- เพิ่ม response schema และ caching

### 9.7 Frontend Web App
- สร้าง frontend project
- ทำ layout หลักและ navigation
- ทำหน้า dashboard
- ทำ stock search component
- ทำ stock detail page
- ทำ historical chart
- ทำ forecast chart overlay
- ทำ summary cards
- ทำ loading, empty, error states
- ใส่ disclaimer

### 9.8 Integration
- เชื่อม frontend กับ backend API
- เชื่อม backend กับ database และ ML outputs
- ทดสอบ flow ตั้งแต่ค้นหาหุ้นจนแสดง forecast
- ตรวจสอบ timezone และวันที่ข้อมูลล่าสุด
- รองรับกรณีไม่มีข้อมูลหรือ forecast ยังไม่พร้อม

### 9.9 Testing
- เขียน unit tests สำหรับ data processing
- เขียน unit tests สำหรับ API
- เขียน tests สำหรับ model evaluation logic
- เขียน frontend component/integration tests
- ทำ end-to-end test สำหรับ flow หลัก
- เตรียม test data สำหรับ dev/staging

### 9.10 Deployment
- เขียน `Dockerfile` สำหรับ service ที่จำเป็น
- ตั้งค่า deployment สำหรับ frontend
- ตั้งค่า deployment สำหรับ API/ML
- ตั้งค่า database และ environment secrets
- ตั้ง health checks และ basic monitoring
- ทดสอบ staging ก่อน production

### 9.11 Observability and Ops
- เพิ่ม application logs
- เพิ่ม error tracking
- เพิ่ม metrics สำหรับ API latency และ job status
- ทำ dashboard ตรวจ data freshness
- ทำ alert เมื่อ ingestion หรือ retraining ล้มเหลว

### 9.12 Documentation
- เขียนวิธี setup local development
- เขียน architecture overview
- เขียน API docs
- เขียนวิธี train/retrain model
- เขียน known limitations

## 10. Suggested Priority

### P0
- Project setup
- Product definition
- System design
- Market data pipeline
- ML baseline
- Backend API
- Frontend MVP
- Integration

### P1
- Testing เพิ่มเติม
- Deployment
- Observability
- Documentation

### P2
- Watchlist
- Alerts
- Portfolio features
- News sentiment
- Multi-model ensemble

## 11. Sprint-Ready First 10 Tasks

1. สร้าง repo และโครงสร้าง `web/api/ml`
2. ตั้งค่า frontend ด้วย `Next.js + TypeScript`
3. ตั้งค่า backend ด้วย `FastAPI` หรือ stack ที่เลือก
4. ออกแบบ database schema สำหรับ `symbols`, `prices`, `forecasts`
5. เชื่อม data source เพื่อดึง historical prices
6. บันทึกข้อมูลหุ้นลง database
7. สร้าง baseline forecast model ตัวแรก
8. เปิด API สำหรับ historical prices และ forecast
9. สร้างหน้า stock detail พร้อม chart
10. เชื่อม frontend กับ API และทดสอบ flow หลัก

## 12. Notes

- เอกสารนี้เหมาะสำหรับใช้เป็นจุดเริ่มต้นของการแตกงานลง `Trello`, `Jira`, หรือ `GitHub Projects`
- ถ้าต้องการเริ่มลงมือทันที ขั้นถัดไปที่เหมาะที่สุดคือสร้างโครงสร้างโปรเจกต์จริงและแตก `P0` เป็น tickets รายงาน
