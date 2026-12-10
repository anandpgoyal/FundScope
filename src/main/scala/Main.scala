
import utils.SparkSessionUtil

object Main {
  def main(args: Array[String]): Unit = {

    val spark = SparkSessionUtil.getSparkSession("FundScope")

    import spark.implicits._

    val funds = Seq(
      ("HDFC", 100.50),
      ("ICICI", 250.75),
      ("SBI", 180.25),
      ("Axis", 95.60)
    )

    val df = funds.toDF("AMC", "NAV")

    df.show()

    spark.stop()
  }
}
