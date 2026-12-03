FROM ://microsoft.com

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV CI=true

CMD ["pytest", "--alluredir=allure-results"]
