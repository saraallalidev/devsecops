terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_container" "web" {
  name          = "pfa-terraform"
  image         = "demo:v1"
  read_only     = true
  tmpfs         = { "/tmp" = "" }
  security_opts = ["no-new-privileges:true"]

  capabilities {
    drop = ["ALL"]
  }

  ports {
    internal = 8000
    external = 8001
  }
}
