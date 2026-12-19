from laptop_intel.analyzers.process_tree import build_process_tree

def test_parent_child_link():
    tree=build_process_tree([{'pid':4,'ppid':1},{'pid':5,'ppid':4}])
    parent=next(x for x in tree if x['pid']==4)
    assert parent['children'][0]['pid']==5
