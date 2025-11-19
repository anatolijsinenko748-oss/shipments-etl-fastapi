1. Technologies
FastAPI
MongoDB
Jinja2 templates
Uvicorn
Pydantic
HTML / CSS
Swagger UI

2. Structure
project/
│── main.py                 
│── db.py                   
│── models.py               
│── utils.py                
│── requirements.txt        
│── templates/
│     └── shipments_list.html
│── static/
      └── styles.css

3. Installation and launch
   1. Clone a repository
      git clone https://github.com/anatolijsinenko748-oss/shipments-etl-fastapi.git
      cd shipments-etl-fastapi
 
  2. Install Dependencies
     pip install -r requirements.txt
  
  3. Configure Environment Variables
     1. Create file .env
     2. MONGO_URI=mongodb://localhost:27017
        MONGO_DB=shipments

  4. Starting the server
     uvicorn main:app --reload

  5. After the launch:
     Swagger UI → http://localhost:8000/docs
     HTML UI → http://localhost:8000/
     API → http://localhost:8000/

  6. Example of imported text
     XYZ789,Tokyo,Rotterdam,delivered,
     AB1234,NYC,Hamburg,in transit

     


