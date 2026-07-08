
def search_documents(documents,query):
    res={}
    query=query.lower()
    
    for filename,text in documents.items():
        lowered=text.lower()
        ind=lowered.find(query)
        if(ind==-1):
            continue
        start=max(ind-100,0)
        snippet=text[start:ind+100]
        res[filename]=snippet
    return res
test_docs = {"test.pdf": "Neural networks are powerful tools for AI"}
print(search_documents(test_docs, "neural"))
print(search_documents(test_docs, "banana"))
print(search_documents({}, "anything"))
