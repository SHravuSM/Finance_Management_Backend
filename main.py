# # from fastapi import FastAPI, File, UploadFile, HTTPException
# # from fastapi.middleware.cors import CORSMiddleware
# # from typing import List
# # import os
# # import shutil
# # from pathlib import Path

# # app = FastAPI()

# # # Enable CORS for frontend communication
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["http://localhost:5173"],  # Add your frontend URL
# #     allow_credentials=True,
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # # Create uploads directory if it doesn't exist
# # UPLOAD_DIR = "uploads"
# # Path(UPLOAD_DIR).mkdir(exist_ok=True)

# # @app.post("/upload")
# # async def upload_files(files: List[UploadFile] = File(...)):
# #     print("files came")
# #     """
# #     Upload multiple files and store them locally
# #     """
# #     try:
# #         uploaded_files = []
        
# #         for file in files:
# #             # Generate unique filename to avoid conflicts
# #             file_extension = os.path.splitext(file.filename)[1]
# #             timestamp = int(time.time())
# #             unique_filename = f"{timestamp}_{file.filename}"
# #             file_path = os.path.join(UPLOAD_DIR, unique_filename)
            
# #             # Save file to local directory
# #             with open(file_path, "wb") as buffer:
# #                 shutil.copyfileobj(file.file, buffer)
            
# #             uploaded_files.append({
# #                 "original_name": file.filename,
# #                 "saved_name": unique_filename,
# #                 "file_path": file_path,
# #                 "file_size": os.path.getsize(file_path)
# #             })
        
# #         return {
# #             "status": "success",
# #             "message": f"Successfully uploaded {len(files)} file(s)",
# #             "files": uploaded_files
# #         }
    
# #     except Exception as e:
# #         raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

# # @app.get("/")
# # async def root():
# #     return {"message": "File Upload API is running"}

# # if __name__ == "__main__":
# #     import uvicorn
# #     import time
# #     uvicorn.run(app, host="0.0.0.0", port=8000)

# from fastapi import FastAPI, File, UploadFile, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from typing import List
# import os
# import shutil
# import time  # Add this import
# from pathlib import Path

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# Bill_Directory = "Bills"
# Path(Bill_Directory).mkdir(exist_ok=True)

# Bank_Statement_Directory = "BankStatements"
# Path(Bank_Statement_Directory).mkdir(exist_ok=True)

# @app.post("/uploadbills")
# async def upload_files(files: List[UploadFile] = File(...)):
#     print("files came")
#     try:
#         uploaded_files = []
        
#         for file in files:
#             file_extension = os.path.splitext(file.filename)[1]
#             timestamp = int(time.time())
#             unique_filename = f"{timestamp}_{file.filename}"
#             file_path = os.path.join(Bill_Directory, unique_filename)
            
#             with open(file_path, "wb") as buffer:
#                 shutil.copyfileobj(file.file, buffer)
            
#             uploaded_files.append({
#                 "original_name": file.filename,
#                 "saved_name": unique_filename,
#                 "file_path": file_path,
#                 "file_size": os.path.getsize(file_path)
#             })
        
#         return {
#             "status": "success",
#             "message": f"Successfully uploaded {len(files)} file(s)",
#             "files": uploaded_files
#         }
    
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

# @app.post("/uploadstatements")
# async def upload_files(files: List[UploadFile] = File(...)):
#     print("files came")
#     try:
#         uploaded_files = []
        
#         for file in files:
#             file_extension = os.path.splitext(file.filename)[1]
#             timestamp = int(time.time())
#             unique_filename = f"{timestamp}_{file.filename}"
#             file_path = os.path.join(Bank_Statement_Directory, unique_filename)
            
#             with open(file_path, "wb") as buffer:
#                 shutil.copyfileobj(file.file, buffer)
            
#             uploaded_files.append({
#                 "original_name": file.filename,
#                 "saved_name": unique_filename,
#                 "file_path": file_path,
#                 "file_size": os.path.getsize(file_path)
#             })
        
#         return {
#             "status": "success",
#             "message": f"Successfully uploaded {len(files)} file(s)",
#             "files": uploaded_files
#         }
    
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

# @app.get("/")
# async def root():
#     return {"message": "File Upload API is running"}

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)


from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from typing import List
import os
import shutil
import time
import json
from pathlib import Path
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "Uploads"
METADATA_FILE = "file_metadata.json"
Path(UPLOAD_DIR).mkdir(exist_ok=True)

def save_file_metadata(file_info):
    """Save file metadata to JSON file"""
    try:
        if os.path.exists(METADATA_FILE):
            with open(METADATA_FILE, 'r') as f:
                metadata = json.load(f)
        else:
            metadata = []
        
        metadata.append(file_info)
        
        with open(METADATA_FILE, 'w') as f:
            json.dump(metadata, f, indent=2)
    except Exception as e:
        print(f"Error saving metadata: {e}")

def load_file_metadata():
    """Load file metadata from JSON file"""
    try:
        if os.path.exists(METADATA_FILE):
            with open(METADATA_FILE, 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error loading metadata: {e}")
        return []

@app.post("/uploadbills")
async def upload_files(files: List[UploadFile] = File(...)):
    print("Files received")
    try:
        uploaded_files = []
        
        for file in files:
            file_extension = os.path.splitext(file.filename)[1]
            timestamp = int(time.time())
            unique_filename = f"{timestamp}_{file.filename}"
            file_path = os.path.join(UPLOAD_DIR, unique_filename)
            
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            file_info = {
                "id": timestamp,
                "original_name": file.filename,
                "saved_name": unique_filename,
                "file_path": file_path,
                "file_size": os.path.getsize(file_path),
                "upload_date": datetime.now().strftime("%Y-%m-%d"),
                "document_type": "Others",  # Default type, can be updated later
                "file_extension": file_extension
            }
            
            # Save metadata
            save_file_metadata(file_info)
            uploaded_files.append(file_info)
        
        return {
            "status": "success",
            "message": f"Successfully uploaded {len(files)} file(s)",
            "files": uploaded_files
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.get("/files")
async def get_all_files():
    """Get all uploaded files metadata"""
    try:
        files = load_file_metadata()
        return {
            "status": "success",
            "files": files,
            "count": len(files)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get files: {str(e)}")

@app.get("/files/{file_id}")
async def get_file_metadata(file_id: int):
    """Get specific file metadata"""
    try:
        files = load_file_metadata()
        file_info = next((f for f in files if f["id"] == file_id), None)
        
        if not file_info:
            raise HTTPException(status_code=404, detail="File not found")
        
        return {
            "status": "success",
            "file": file_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get file: {str(e)}")

@app.get("/download/{file_id}")
async def download_file(file_id: int):
    """Download a file by ID"""
    try:
        files = load_file_metadata()
        file_info = next((f for f in files if f["id"] == file_id), None)
        
        if not file_info:
            raise HTTPException(status_code=404, detail="File not found")
        
        file_path = file_info["file_path"]
        
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="File not found on disk")
        
        return FileResponse(
            path=file_path,
            filename=file_info["original_name"],
            media_type='application/octet-stream'
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {str(e)}")

@app.get("/view/{file_id}")
async def view_file(file_id: int):
    """View a file (for images, PDFs, etc.)"""
    try:
        files = load_file_metadata()
        file_info = next((f for f in files if f["id"] == file_id), None)
        
        if not file_info:
            raise HTTPException(status_code=404, detail="File not found")
        
        file_path = file_info["file_path"]
        
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="File not found on disk")
        
        # Determine media type based on file extension
        extension = file_info["file_extension"].lower()
        media_type_map = {
            '.pdf': 'application/pdf',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.txt': 'text/plain',
            '.doc': 'application/msword',
            '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        }
        
        media_type = media_type_map.get(extension, 'application/octet-stream')
        
        return FileResponse(
            path=file_path,
            filename=file_info["original_name"],
            media_type=media_type
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"View failed: {str(e)}")

@app.delete("/files/{file_id}")
async def delete_file(file_id: int):
    """Delete a file"""
    try:
        files = load_file_metadata()
        file_info = next((f for f in files if f["id"] == file_id), None)
        
        if not file_info:
            raise HTTPException(status_code=404, detail="File not found")
        
        # Remove file from disk
        if os.path.exists(file_info["file_path"]):
            os.remove(file_info["file_path"])
            print(f"Deleted file from disk: {file_info['file_path']}")
        else:
            print(f"File not found on disk: {file_info['file_path']}")
        
        # Remove from metadata
        updated_files = [f for f in files if f["id"] != file_id]
        with open(METADATA_FILE, 'w') as f:
            json.dump(updated_files, f, indent=2)
        
        print(f"Removed file from metadata. Remaining files: {len(updated_files)}")
        
        return {
            "status": "success",
            "message": "File deleted successfully",
            "deleted_file_id": file_id,
            "remaining_files": len(updated_files)
        }
    
    except Exception as e:
        print(f"Delete error: {e}")
        raise HTTPException(status_code=500, detail=f"Delete failed: {str(e)}")

@app.get("/")
async def root():
    return {"message": "File Upload API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)