
package utils

import org.apache.spark.sql.SparkSession

object SparkSessionUtil {

  def getSparkSession(appName: String): SparkSession = {
    SparkSession.builder()
      .appName(appName)
      .master("local[*]")
      .getOrCreate()
  }

}
