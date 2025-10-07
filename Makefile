.PHONY: build diagram clean

build:
	docker compose build

diagram:
	mkdir -p out
docker compose run --rm diagram

clean:
	rm -rf out
