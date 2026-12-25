# Build all Indonesian extension APKs and generate index.min.json + repo.json
MODULES := $(shell find src/id -mindepth 1 -maxdepth 1 -type d -printf ':src:id:%f ' | sed 's/^:/src:id:/')

build:
	./gradlew assembleRelease --console=plain

.PHONY: build publish

publish: build
	python3 scripts/publish-repo.py