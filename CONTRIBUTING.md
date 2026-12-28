# Contributing

Choose an open issue and create a topic branch from main. Keep changes scoped to its acceptance criteria. Follow the [setup guide](README.md) and run `make check` in the active virtual environment.

Use synthetic data and local mocks. Keep secrets, host identifiers, Terraform state and generated plans out of commits and logs. Track the Terraform provider lock file when introduced.

Link the issue in your pull request. Include sanitized test output and describe any untested behavior. For Docker work, identify the resources you created, verify unrelated stacks remain healthy and remove only your own test resources.
