# משתמשים ב-Ubuntu בסיסי
FROM ubuntu:22.04

# עדכון והתקנת כלים בסיסיים
RUN apt-get update && apt-get install -y \
    iputils-ping \
    procps \
    nano \
    curl \
    bash

# תיקיית עבודה בתוך ה-container
WORKDIR /sandbox

# פקודת ברירת מחדל
CMD ["/bin/bash"]
