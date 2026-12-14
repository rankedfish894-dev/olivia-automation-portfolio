# Current demo verification

The community-operations workflow is a sanitized portfolio demo that uses fictional data. Its exported workflow is not connected to a live messaging provider, member database, or production community.

The repository’s offline test harness was run from the project root with `python3 scripts/test_workflow.py`. All eight tests passed, covering routine FAQs, onboarding, unsupported questions, invalid or missing message text, and duplicate events. These tests exercise the local harness; they do not verify a live n8n webhook or external integration.

The export uses a deterministic mock classifier. Google Sheets-style records are proposed output structures only. No real member data or credentials are required to run the offline tests.
