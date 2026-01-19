# NVI Python Backend Developer Test Task

## Запуск
1. Добавить файл ```.env``` с переменными окружения (пример в ```.env.example```)
2. Запустить проект командой ```docker-compose up --build -d``` из корня
3. Документация сервиса будет доступна по адресу ```http://localhost:8000/docs``` 


## Примеры запросов

### Создать видео

```
curl -X POST "http://localhost:8000/videos" \
-H "Content-Type: application/json" \
-d '{
"video_path": "/storage/camera1/2024-01-15_10-30-00.mp4",
"start_time": "2024-01-15T10:30:00",
"duration": "PT1H",
"camera_number": 1,
"location": "Entrance"
}'
```

### Получить все видео

```
curl "http://localhost:8000/videos"
```

### Получить видео с фильтрацией

```
curl "http://localhost:8000/videos?camera_number=1&camera_number=2&status=new&status=transcoded&location=Entrance&location=Exit"
```

### Получить видео по ID

```
curl "http://localhost:8000/videos/1"
```

### Обновить статус

```
curl -X PATCH "http://localhost:8000/videos/1/status" \
-H "Content-Type: application/json" \
-d '{"status": "transcoded"}'
```