BASE=http://127.0.0.1:5000/api/tasks

# 1. GET all tasks
curl -i $BASE

# 2. POST a new task
curl -i -X POST $BASE \
     -H "Content-Type: application/json" \
     -d '{"title":"Test with curl"}'

# 3. PATCH task 2 as done
curl -i -X PATCH $BASE/2 \
     -H "Content-Type: application/json" \
     -d '{"done": true}'

# 4. DELETE task 2
curl -i -X DELETE $BASE/2

# 5. DELETE task 2 again
curl -i -X DELETE $BASE/2