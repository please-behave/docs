# Working on the Docs

## Documentation

- This repository holds user documentation. It explains usage and never overrides the Why artifacts of the components. If the documentation and a Why artifact differ, the Why artifact is right: investigate and fix the documentation.
- The Docker Compose example and its synthetic sender key live in `compose/`.
  Cover example setups with integration tests.
- The pre-push rule `example-setup-test` needs Docker with the Compose plugin and the
  images from `docker compose -f compose/compose.yaml --profile collector pull`.
  Docker allocates free loopback ports for each run.
- The rule and adapter examples live in `examples/`. Keep `tests/rule-examples.sh` in step with them.
- Use draft entries for unwritten chapters. Use relative paths for links within the book and keep diagrams as SVG files alongside the sources.
