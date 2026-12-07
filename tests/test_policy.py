import unittest
from dreamco_devops_infrastructure.policy import validate_manifest,BuddyEnvelope,sign_envelope,verify_envelope
class DevOpsPolicyTests(unittest.TestCase):
    def test_minimal_private_manifest_passes(self):
        m={"schema":"dreamco.infrastructure_manifest.v1","resources":[{"name":"db","kind":"database","owner":"platform","environment":"production","network_exposure":"private","permissions":["read","write"],"encryption":"enabled","rollback_plan":True}]}
        self.assertTrue(validate_manifest(m).passed)
    def test_public_wildcard_unencrypted_or_no_rollback_is_blocked(self):
        m={"schema":"dreamco.infrastructure_manifest.v1","resources":[{"name":"bad","kind":"bucket","owner":"ops","environment":"production","network_exposure":"public","permissions":["*"],"encryption":"disabled","rollback_plan":False}]}
        r=validate_manifest(m);self.assertFalse(r.passed);self.assertGreaterEqual(len(r.blockers),4)
    def test_duplicate_names_block(self):
        base={"kind":"service","owner":"ops","environment":"staging","permissions":[],"rollback_plan":True}
        r=validate_manifest({"schema":"dreamco.infrastructure_manifest.v1","resources":[dict(base,name="x"),dict(base,name="x")]})
        self.assertFalse(r.passed)
    def test_envelope(self):
        e=BuddyEnvelope("t","DreamCo-Technologies/dreamco-devops-infrastructure","validate","2026-12-03T00:00:00Z",{})
        s=sign_envelope(e,b"key");self.assertTrue(verify_envelope(s,b"key","DreamCo-Technologies/dreamco-devops-infrastructure"))
if __name__=="__main__":unittest.main()
