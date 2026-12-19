def build_process_tree(rows):
    nodes={p['pid']:{**p,'children':[]} for p in rows}; roots=[]
    for node in nodes.values():
        parent=nodes.get(node.get('ppid'))
        if parent and parent['pid']!=node['pid']: parent['children'].append(node)
        else: roots.append(node)
    return roots
