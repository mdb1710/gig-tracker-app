def gig_to_dict(row):
    return {
        "id": row.id,
        "title": row.title,
        "description": row.description,
        "rate": row.rate,
        "gig_type": row.gig_type,
        "status": row.status,
        "user_id": row.user_id
    }