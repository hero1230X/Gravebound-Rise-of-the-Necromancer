undefined

def test_release_gate_accepts_max_health_query_in_entity_animation_context():
    files = source_files()
    path = "Gravebound_RP/entity/skeletal_thrall.entity.json"
    data = json.loads(files[path])
    animate = data["minecraft:client_entity"]["description"]["scripts"]["animate"]
    animate.append({"rank_check": "query.max_health >= 62"})
    files[path] = json.dumps(data).encode()
    audit_source_files(files, (2, 42, 28))
