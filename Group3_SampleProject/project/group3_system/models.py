from django.db import models

class Product(models.Model):
    """
    A model to represent a product card with a title, description, and image.
    Now includes price.
    """
    title = models.CharField(
        max_length=200,
        help_text="The main title for the product card (e.g., 'Paint Brush')."
    )
    description = models.TextField(
        blank=True,
        help_text="The descriptive text for the product card."
    )
    

    price = models.DecimalField(
        max_digits=10,      
        decimal_places=2,  
        default=0.00,      
        help_text="The price of the product (e.g., '25.00')."
    )


    image = models.ImageField(
        upload_to='products/', 
        blank=True,
        null=True,
        help_text="The image for the product card."
    )

    def __str__(self):
        """
        String representation of the Product model.
        """
        return self.title

    class Meta:
        verbose_name = "Product Card"
        verbose_name_plural = "Product Cards"