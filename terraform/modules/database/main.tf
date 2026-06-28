resource "aws_dynamodb_table" "orders" {
  name           = var.order_table_name
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "orderId"

  attribute {
    name = "orderId"
    type = "S"
  }
}

resource "aws_elasticache_replication_group" "redis" {
  replication_group_id = var.redis_cluster_id
  description          = "Grocery Delivery Redis Cache"
  node_type            = "cache.t3.micro"
  num_cache_clusters    = 1
  engine               = "redis"
}

variable "order_table_name" {}
variable "redis_cluster_id" {}
