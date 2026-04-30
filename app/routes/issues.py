import uuid
from fastapi import APIRouter,HTTPException,status
from app.schemas import IssueCreate,IssueOutput,IssueUpdate,IssueStatus
from app.storage import load_data,save_data


router = APIRouter(prefix="/api/v1/issues", tags=["Issues"])

@router.get("/", response_model=list[IssueOutput])
def get_issues():
    """Retrieve all issues"""
    issues=load_data()
    return issues

@router.post("/", response_model=IssueOutput, status_code=status.HTTP_201_CREATED)
def create_issue(issue: IssueCreate):
    """Creates a new issue"""
    issues=load_data()
    new_issue= {
        "id":str(uuid.uuid4()),
        "title":issue.title,
        "description":issue.description,
        "priority":issue.priority,
        "status":IssueStatus.OPEN
    }
    
    issues.append(new_issue)
    save_data(issues)
    return new_issue

@router.get("/{issue_id}",response_model=IssueOutput)
def get_issue(issue_id: str):
    """Get a single issue"""
    issues=load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Issue not present")

@router.put("/{issue_id}",response_model=IssueOutput)
def update_issue(issue_id: str, issue: IssueUpdate):
    issues= load_data()
    for index, existing_issue in enumerate(issues):
        if existing_issue["id"] == issue_id:
            updated_issue= existing_issue.copy()
            if issue.title is not None:
                updated_issue["title"]=issue.title
            if issue.description is not None:
                updated_issue["description"]=issue.description
            if issue.priority is not None:
                updated_issue["priority"]=issue.priority
            if issue.status is not None:
                updated_issue["status"]=issue.status
                
            issues[index]= updated_issue
            save_data(issues)
            return updated_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Issue was not found so it can't be updated")
                




@router.delete("/{issue_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    issues= load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            issues.remove(issue)
            save_data(issues)
            return issue      
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Issue was not found so it can't be deleted")