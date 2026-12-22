import { useState, type ChangeEvent, type FormEvent } from "react";
import { useParams, Link } from "react-router-dom";
import {
    HiStar,
    HiOutlineShoppingCart,
    HiOutlineBookOpen,
    HiOutlineCalendar,
    HiOutlineLanguage,
    HiOutlineUser,
    HiOutlineChatBubbleLeftRight,
    HiOutlineHeart,
    HiHeart,
} from "react-icons/hi2";

// Interfaces based on API response structures
interface BookDetailAuthor {
    id: number;
    name: string;
}

interface BookDetailTranslator {
    id: number;
    name: string;
}

interface BookDetailCategory {
    id: number;
    title: string;
}

interface BookDetailPublisher {
    id: number;
    name: string;
}

interface BookDetailSection {
    id: number;
    order: number;
    section_type: string;
    text: string;
    image: string | null;
}

interface BookDetailData {
    id: number;
    name: string;
    avatar: string | null;
    price: string;
    number_of_pages: number;
    publication_date: string;
    language: string;
    inventory: number;
    is_favorited: boolean;
    rating_average: number;
    ratings_count: number;
    details: BookDetailSection[];
    authors: BookDetailAuthor[];
    translators: BookDetailTranslator[];
    categories: BookDetailCategory[];
    publisher: BookDetailPublisher;
}

interface CommentItem {
    id: number;
    username: string;
    avatar: string | null;
    body: string;
    created_at: string;
}

interface CommentsApiResponse {
    count: number;
    pages: number;
    current_page: number;
    page_size: number;
    next: string | null;
    previous: string | null;
    results: CommentItem[];
}

// Number formatter for Persian currency and digits
const priceFormatter = new Intl.NumberFormat("fa-IR");

function formatPrice(priceStr: string): string {
    const num = Number(priceStr);
    if (isNaN(num)) return priceStr;
    return `${priceFormatter.format(num)} تومان`;
}

// Main Component
export default function BookDetailPage() {
    const { id } = useParams<{ id: string }>();

    // Mock initial data based on the provided API structures for UI development
    const [book] = useState<BookDetailData>({
        id: Number(id) || 1,
        name: "عادت های اتمی",
        avatar: null,
        price: "29700",
        number_of_pages: 50,
        publication_date: "2001-12-10",
        language: "فارسی",
        inventory: 14,
        is_favorited: false,
        rating_average: 4.5,
        ratings_count: 128,
        details: [
            {
                id: 1,
                order: 1,
                section_type: "text",
                text: "عادت‌های اتمی راهنمایی عملی برای ایجاد تغییرات کوچک اما مؤثر در زندگی روزمره است. جیمز کلیر در این کتاب نشان می‌دهد چگونه سیستم‌های کوچک می‌توانند نتایج شگفت‌انگیزی خلق کنند.",
                image: null,
            },
        ],
        authors: [{ id: 1, name: "جیمز کلیر" }],
        translators: [{ id: 1, name: "هادی بهمنی" }],
        categories: [{ id: 1, title: "توسعه فردی" }],
        publisher: { id: 1, name: "نشر نوین" },
    });

    const [commentsData, setCommentsData] = useState<CommentsApiResponse>({
        count: 2,
        pages: 1,
        current_page: 1,
        page_size: 10,
        next: null,
        previous: null,
        results: [
            {
                id: 2,
                username: "ryan",
                avatar: null,
                body: "اصلا توصیه نمیکنم",
                created_at: "2026-12-21T01:38:19.038836Z",
            },
            {
                id: 1,
                username: "jack-1",
                avatar: null,
                body: "خیلی خوبه",
                created_at: "2026-12-21T01:36:36.426760Z",
            },
        ],
    });

    // Local interactive states for UI testing
    const [isFavorite, setIsFavorite] = useState<boolean>(book.is_favorited);
    const [newCommentText, setNewCommentText] = useState<string>("");
    const [cartQuantity, setCartQuantity] = useState<number>(0);

    // Toggle favorite state handler
    const handleToggleFavorite = () => {
        setIsFavorite((prev) => !prev);
    };

    // Add to cart action handler
    const handleAddToCart = () => {
        setCartQuantity((prev) => prev + 1);
    };

    // Handle new comment input change
    const handleCommentChange = (e: ChangeEvent<HTMLTextAreaElement>) => {
        setNewCommentText(e.target.value);
    };

    // Handle submit new comment form
    const handleCommentSubmit = (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        if (!newCommentText.trim()) return;

        const newComment: CommentItem = {
            id: Date.now(),
            username: "ryan", // current logged in user mock
            avatar: null,
            body: newCommentText.trim(),
            created_at: new Date().toISOString(),
        };

        setCommentsData((prev) => ({
            ...prev,
            count: prev.count + 1,
            results: [newComment, ...prev.results],
        }));

        setNewCommentText("");
    };

    return (
        <main className="font-DanaRegular min-h-screen bg-slate-50/60 pt-6 pb-16 text-slate-800">
            <div className="container mx-auto px-4 lg:px-2.5">
                {/* Breadcrumb Navigation */}
                <nav className="font-IRANYekanXMedium mb-6 flex items-center gap-2 text-xs text-slate-500">
                    <Link
                        to="/"
                        className="transition-colors hover:text-orange-600"
                    >
                        خانه
                    </Link>
                    <span>/</span>
                    <Link
                        to="/store"
                        className="transition-colors hover:text-orange-600"
                    >
                        فروشگاه کتاب
                    </Link>
                    <span>/</span>
                    <span className="font-semibold text-slate-800">
                        {book.name}
                    </span>
                </nav>

                {/* Main Book Overview Section */}
                <section className="mb-12 grid grid-cols-1 gap-8 lg:grid-cols-12">
                    {/* Left/Top: Cover & Quick Actions (Col 4) */}
                    <div className="flex flex-col gap-4 lg:col-span-4">
                        <div className="relative flex aspect-3/4 w-full items-center justify-center overflow-hidden rounded-3xl border border-slate-200/80 bg-white p-4 shadow-sm">
                            {book.avatar ? (
                                <img
                                    src={book.avatar}
                                    alt={book.name}
                                    className="h-full w-full rounded-2xl object-cover"
                                />
                            ) : (
                                <div className="flex flex-col items-center justify-center gap-2 text-slate-400">
                                    <HiOutlineBookOpen className="h-16 w-16 stroke-1 text-orange-500/60" />
                                    <span className="font-MorabbaBold text-lg text-slate-600">
                                        {book.name}
                                    </span>
                                </div>
                            )}

                            {/* Favorite Button */}
                            <button
                                onClick={handleToggleFavorite}
                                aria-label="افزودن به علاقه‌مندی‌ها"
                                className="absolute top-6 left-6 rounded-full border border-slate-100 bg-white/90 p-3 text-rose-500 shadow-md backdrop-blur-md transition-all duration-300 hover:scale-110 active:scale-95"
                            >
                                {isFavorite ? (
                                    <HiHeart className="h-5 w-5 fill-rose-500" />
                                ) : (
                                    <HiOutlineHeart className="h-5 w-5" />
                                )}
                            </button>
                        </div>
                    </div>

                    {/* Right/Main: Information & Buy Box (Col 8) */}
                    <div className="flex flex-col justify-between rounded-3xl border border-slate-200/80 bg-white p-6 shadow-xs sm:p-8 lg:col-span-8">
                        <div>
                            {/* Categories Badge & Ratings */}
                            <div className="mb-3 flex flex-wrap items-center justify-between gap-4">
                                <div className="flex items-center gap-2">
                                    {book.categories.map((cat) => (
                                        <span
                                            key={cat.id}
                                            className="font-IRANYekanXMedium rounded-full bg-orange-50 px-3 py-1 text-xs font-semibold text-orange-600"
                                        >
                                            {cat.title}
                                        </span>
                                    ))}
                                    <span className="text-xs text-slate-400">
                                        |
                                    </span>
                                    <span className="font-IRANYekanXMedium text-xs text-slate-500">
                                        ناشر:{" "}
                                        <strong className="text-slate-700">
                                            {book.publisher.name}
                                        </strong>
                                    </span>
                                </div>

                                <div className="flex items-center gap-1.5 rounded-full bg-amber-50 px-3 py-1">
                                    <HiStar className="h-4 w-4 fill-amber-500 text-amber-500" />
                                    <span className="font-IRANYekanXMedium text-xs font-bold text-slate-700">
                                        {book.rating_average}
                                    </span>
                                    <span className="text-xs text-slate-400">
                                        ({book.ratings_count} نظر)
                                    </span>
                                </div>
                            </div>

                            {/* Book Title */}
                            <h1 className="font-MorabbaBold mb-4 text-2xl text-slate-900 sm:text-4xl">
                                {book.name}
                            </h1>

                            {/* Authors & Translators */}
                            <div className="font-IRANYekanXMedium mb-6 space-y-1.5 text-sm text-slate-600">
                                <p>
                                    نویسنده:{" "}
                                    <span className="font-semibold text-slate-900">
                                        {book.authors
                                            .map((a) => a.name)
                                            .join("، ")}
                                    </span>
                                </p>
                                {book.translators.length > 0 && (
                                    <p>
                                        مترجم:{" "}
                                        <span className="font-semibold text-slate-900">
                                            {book.translators
                                                .map((t) => t.name)
                                                .join("، ")}
                                        </span>
                                    </p>
                                )}
                            </div>

                            {/* Book Specifications Grid */}
                            <div className="mb-6 grid grid-cols-2 gap-3 border-y border-slate-100 py-4 sm:grid-cols-4">
                                <div className="flex items-center gap-2.5">
                                    <div className="rounded-xl bg-slate-50 p-2 text-slate-500">
                                        <HiOutlineBookOpen className="h-5 w-5" />
                                    </div>
                                    <div>
                                        <span className="font-IRANYekanXMedium block text-xs text-slate-400">
                                            تعداد صفحه
                                        </span>
                                        <span className="font-IRANYekanXMedium text-sm font-semibold text-slate-800">
                                            {book.number_of_pages} صفحه
                                        </span>
                                    </div>
                                </div>

                                <div className="flex items-center gap-2.5">
                                    <div className="rounded-xl bg-slate-50 p-2 text-slate-500">
                                        <HiOutlineLanguage className="h-5 w-5" />
                                    </div>
                                    <div>
                                        <span className="font-IRANYekanXMedium block text-xs text-slate-400">
                                            زبان کتاب
                                        </span>
                                        <span className="font-IRANYekanXMedium text-sm font-semibold text-slate-800">
                                            {book.language}
                                        </span>
                                    </div>
                                </div>

                                <div className="flex items-center gap-2.5">
                                    <div className="rounded-xl bg-slate-50 p-2 text-slate-500">
                                        <HiOutlineCalendar className="h-5 w-5" />
                                    </div>
                                    <div>
                                        <span className="font-IRANYekanXMedium block text-xs text-slate-400">
                                            تاریخ انتشار
                                        </span>
                                        <span className="font-IRANYekanXMedium ltr text-right text-sm font-semibold text-slate-800">
                                            {book.publication_date}
                                        </span>
                                    </div>
                                </div>

                                <div className="flex items-center gap-2.5">
                                    <div className="rounded-xl bg-slate-50 p-2 text-slate-500">
                                        <HiOutlineUser className="h-5 w-5" />
                                    </div>
                                    <div>
                                        <span className="font-IRANYekanXMedium block text-xs text-slate-400">
                                            موجودی انبار
                                        </span>
                                        <span className="font-IRANYekanXMedium text-sm font-semibold text-slate-800">
                                            {book.inventory} عدد
                                        </span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Price & Purchase Footer Bar */}
                        <div className="flex flex-col items-center justify-between gap-4 border-t border-slate-100 pt-4 sm:flex-row">
                            <div className="flex flex-col">
                                <span className="font-IRANYekanXMedium text-xs text-slate-400">
                                    قیمت نهایی
                                </span>
                                <span className="font-MorabbaBold text-2xl text-slate-900">
                                    {formatPrice(book.price)}
                                </span>
                            </div>

                            <button
                                onClick={handleAddToCart}
                                className="font-IRANYekanXMedium inline-flex w-full items-center justify-center gap-2.5 rounded-xl bg-linear-to-r from-amber-500 to-orange-600 px-8 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-98 sm:w-auto"
                            >
                                <HiOutlineShoppingCart className="h-5 w-5" />
                                <span>
                                    {cartQuantity > 0
                                        ? `افزوده شده (${cartQuantity})`
                                        : "افزودن به سبد خرید"}
                                </span>
                            </button>
                        </div>
                    </div>
                </section>

                {/* Details / Description Section */}
                <section className="mb-8 rounded-3xl border border-slate-200/80 bg-white p-6 shadow-xs sm:p-8">
                    <h2 className="font-MorabbaBold mb-4 border-b border-slate-100 pb-3 text-xl text-slate-900">
                        درباره کتاب
                    </h2>
                    <div className="font-DanaRegular space-y-4 text-sm leading-relaxed text-slate-600 sm:text-base">
                        {book.details.map((detail) => (
                            <p key={detail.id}>{detail.text}</p>
                        ))}
                    </div>
                </section>

                {/* User Comments Section */}
                <section className="rounded-3xl border border-slate-200/80 bg-white p-6 shadow-xs sm:p-8">
                    <div className="mb-6 flex items-center justify-between border-b border-slate-100 pb-4">
                        <h2 className="font-MorabbaBold flex items-center gap-2 text-xl text-slate-900">
                            <HiOutlineChatBubbleLeftRight className="h-6 w-6 text-orange-500" />
                            <span>نظرات کاربران ({commentsData.count})</span>
                        </h2>
                    </div>

                    {/* New Comment Form */}
                    <form
                        onSubmit={handleCommentSubmit}
                        className="mb-8 space-y-3"
                    >
                        <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                            نظر خود را درباره این کتاب بنویسید:
                        </label>
                        <textarea
                            rows={3}
                            value={newCommentText}
                            onChange={handleCommentChange}
                            placeholder="متن نظر..."
                            className="w-full rounded-2xl border border-slate-200 bg-slate-50/50 p-4 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:bg-white focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                        />
                        <div className="flex justify-end">
                            <button
                                type="submit"
                                className="font-IRANYekanXMedium rounded-xl bg-slate-900 px-6 py-2.5 text-xs font-bold text-white transition-colors hover:bg-slate-800 sm:text-sm"
                            >
                                ثبت نظر
                            </button>
                        </div>
                    </form>

                    {/* Comments List */}
                    <div className="space-y-4">
                        {commentsData.results.map((comment) => (
                            <div
                                key={comment.id}
                                className="flex flex-col gap-2 rounded-2xl border border-slate-100 bg-slate-50/70 p-4 transition-all hover:bg-slate-50 sm:p-5"
                            >
                                <div className="flex items-center justify-between">
                                    <div className="flex items-center gap-2">
                                        <div className="flex h-8 w-8 items-center justify-center rounded-full bg-orange-100 text-xs font-bold text-orange-600">
                                            {comment.username
                                                .charAt(0)
                                                .toUpperCase()}
                                        </div>
                                        <span className="font-IRANYekanXMedium text-xs font-semibold text-slate-800 sm:text-sm">
                                            {comment.username}
                                        </span>
                                    </div>
                                    <span className="ltr font-IRANYekanXMedium text-xs text-slate-400">
                                        {new Date(
                                            comment.created_at,
                                        ).toLocaleDateString("fa-IR")}
                                    </span>
                                </div>
                                <p className="font-DanaRegular pr-10 text-xs text-slate-600 sm:text-sm">
                                    {comment.body}
                                </p>
                            </div>
                        ))}
                    </div>
                </section>
            </div>
        </main>
    );
}
