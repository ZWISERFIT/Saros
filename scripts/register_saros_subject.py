#!/usr/bin/env python3
"""Register saros-store-ops in RAL identity layer.

依据：167号呈批件 Phase 2 前置条件。
"""
import sys
sys.path.insert(0, '/home/agentuser/ral-core')

from ral.locator import db
from ral.identity.api import Identity
from ral.identity import store as identity_store

conn = db.open_index()
identity = Identity(conn, actor='saros-bootstrap', runtime='saros')

# subject_id format: kind:name (e.g. runtime_avatar:saros-store-ops)
SUBJECT_ID = 'runtime:saros-store-ops'

# Check if already exists
if identity_store.exists(conn, SUBJECT_ID):
    print('ALREADY_EXISTS: ' + SUBJECT_ID + ' already registered')
else:
    subject_id = identity.register_subject(
        kind='runtime',
        name='saros-store-ops',
        display_name='Saros - Momo store operations runtime avatar',
        authorized_by='founder-approval-167'
    )
    print('REGISTERED: subject_id=' + subject_id)

# Verify
exists = identity_store.exists(conn, SUBJECT_ID)
print('VERIFY: exists=' + str(exists))
conn.close()
